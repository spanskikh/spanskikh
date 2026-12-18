"""Read-only cluster rollup and HITL UAT sign-off HTTP dashboard."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.parse import parse_qs, urlsplit

BIND_HOST: str = "127.0.0.1"
EXPECTED_SCHEMA_VERSION: str = "1.0.0"
ALLOWED_REPORT_STATUSES: frozenset[str] = frozenset({"OK", "WARN", "ERROR"})
ALLOWED_REPORT_KEYS: frozenset[str] = frozenset(
    {
        "schema_version",
        "repo",
        "domain",
        "generated_at_utc",
        "status",
        "metrics",
        "alerts",
    }
)
REQUIRED_REPORT_KEYS: frozenset[str] = frozenset(
    {"schema_version", "domain", "status", "metrics", "alerts"}
)
ALLOWED_VERDICTS: frozenset[str] = frozenset({"APPROVED", "HOLD", "REJECTED"})
ALLOWED_SIGNOFF_FIELDS: frozenset[str] = frozenset(
    {"reviewer", "verdict", "scope", "commit_sha", "note"}
)
_HEX_RE: re.Pattern[str] = re.compile(r"^[0-9a-fA-F]{1,64}$")
MAX_BODY_BYTES: int = 65_536
MAX_RECENT_AUDIT_ENTRIES: int = 50


@dataclass(frozen=True)
class ReportRow:
    """Normalized display row for one ClusterDomainReport JSON snapshot."""

    filename: str
    repo: str
    domain: str
    schema_version: str
    status: str
    metrics_text: str
    alert_count: int
    error: str = ""


@dataclass(frozen=True)
class SignoffEntry:
    """Normalized display row for one JSONL UAT sign-off audit entry."""

    timestamp: str
    reviewer: str
    verdict: str
    scope: str
    commit_sha: str
    note: str
    invalid: bool = False


def _utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 Z format."""
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _parse_report_file(path: Path) -> ReportRow:
    """Read and validate one ClusterDomainReport JSON file fail-closed."""
    try:
        raw_text = path.read_text(encoding="utf-8")
        payload = json.loads(raw_text)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return ReportRow(
            filename=path.name,
            repo="-",
            domain="-",
            schema_version="-",
            status="INVALID",
            metrics_text="-",
            alert_count=0,
            error=f"Unreadable JSON: {exc}",
        )

    if not isinstance(payload, dict):
        return ReportRow(
            filename=path.name,
            repo="-",
            domain="-",
            schema_version="-",
            status="INVALID",
            metrics_text="-",
            alert_count=0,
            error="JSON root must be an object",
        )

    keys = set(payload.keys())
    extra_keys = sorted(keys - ALLOWED_REPORT_KEYS)
    missing_keys = sorted(REQUIRED_REPORT_KEYS - keys)
    if extra_keys or missing_keys:
        return ReportRow(
            filename=path.name,
            repo="-",
            domain="-",
            schema_version=str(payload.get("schema_version", "-")),
            status="INVALID",
            metrics_text="-",
            alert_count=0,
            error=f"Invalid keys (missing={missing_keys}, extra={extra_keys})",
        )

    schema_version = payload["schema_version"]
    if schema_version != EXPECTED_SCHEMA_VERSION:
        return ReportRow(
            filename=path.name,
            repo=str(payload.get("repo", "-")),
            domain=str(payload.get("domain", "-")),
            schema_version=str(schema_version),
            status="INVALID",
            metrics_text="-",
            alert_count=0,
            error=f"Unsupported schema_version: {schema_version!r}",
        )

    domain = payload["domain"]
    status = payload["status"]
    metrics = payload["metrics"]
    alerts = payload["alerts"]
    repo = payload.get("repo", path.stem)
    generated_at = payload.get("generated_at_utc")

    if not isinstance(domain, str) or not domain.strip():
        return _invalid_row(path.name, "domain must be a non-empty string")
    if not isinstance(repo, str) or not repo.strip():
        return _invalid_row(path.name, "repo must be a non-empty string")
    if generated_at is not None and (
        not isinstance(generated_at, str) or not generated_at.strip()
    ):
        return _invalid_row(
            path.name, "generated_at_utc must be a non-empty string"
        )
    if not isinstance(status, str) or status not in ALLOWED_REPORT_STATUSES:
        return _invalid_row(path.name, f"Invalid status: {status!r}")
    if not isinstance(metrics, dict):
        return _invalid_row(path.name, "metrics must be a JSON object")
    if not isinstance(alerts, list) or not all(
        isinstance(item, str) for item in alerts
    ):
        return _invalid_row(path.name, "alerts must be a list of strings")

    metrics_text = json.dumps(metrics, sort_keys=True, ensure_ascii=True)
    return ReportRow(
        filename=path.name,
        repo=repo.strip(),
        domain=domain.strip(),
        schema_version=EXPECTED_SCHEMA_VERSION,
        status=status,
        metrics_text=metrics_text,
        alert_count=len(alerts),
    )


def _invalid_row(filename: str, error: str) -> ReportRow:
    """Build a fail-closed INVALID ReportRow for a malformed snapshot."""
    return ReportRow(
        filename=filename,
        repo="-",
        domain="-",
        schema_version="-",
        status="INVALID",
        metrics_text="-",
        alert_count=0,
        error=error,
    )


def load_domain_reports(reports_dir: Path) -> list[ReportRow]:
    """Load ClusterDomainReport v1.0.0 JSON snapshots read-only from a dir.

    Args:
        reports_dir: Directory containing exported *.json domain snapshots.

    Returns:
        Ordered list of ReportRow objects; empty list when dir has no JSON.
    """
    if not reports_dir.is_dir():
        return []
    json_files = [
        path for path in sorted(reports_dir.glob("*.json")) if path.is_file()
    ]
    return [_parse_report_file(path) for path in json_files]


def validate_signoff_payload(raw: dict[str, object]) -> dict[str, str]:
    """Validate a HITL UAT sign-off payload fail-closed.

    Args:
        raw: Mapping of submitted sign-off form or JSON fields.

    Returns:
        Normalized sign-off dict with server-generated UTC timestamp.

    Raises:
        TypeError: If any submitted field value is not a string.
        ValueError: If unknown fields appear or any value fails validation.
    """
    extra_fields = sorted(set(raw.keys()) - ALLOWED_SIGNOFF_FIELDS)
    if extra_fields:
        msg = f"Unknown fields rejected: {', '.join(extra_fields)}"
        raise ValueError(msg)

    for key, val in raw.items():
        if not isinstance(val, str):
            msg = f"Field {key!r} must be a string"
            raise TypeError(msg)

    reviewer_raw = raw.get("reviewer", "")
    verdict_raw = raw.get("verdict", "")
    scope_raw = raw.get("scope", "")
    commit_sha_raw = raw.get("commit_sha", "")
    note_raw = raw.get("note", "")

    assert isinstance(reviewer_raw, str)
    assert isinstance(verdict_raw, str)
    assert isinstance(scope_raw, str)
    assert isinstance(commit_sha_raw, str)
    assert isinstance(note_raw, str)

    reviewer = reviewer_raw.strip()
    verdict = verdict_raw.strip()
    scope = scope_raw.strip()
    commit_sha = commit_sha_raw.strip()
    note = note_raw.strip()

    if not reviewer:
        msg = "Field 'reviewer' is required and must be non-empty"
        raise ValueError(msg)
    if verdict not in ALLOWED_VERDICTS:
        msg = "Field 'verdict' must be APPROVED, HOLD, or REJECTED"
        raise ValueError(msg)
    if not scope:
        msg = "Field 'scope' is required and must be non-empty"
        raise ValueError(msg)
    if commit_sha and _HEX_RE.fullmatch(commit_sha) is None:
        msg = "Field 'commit_sha' must be a valid hex string (1-64 chars)"
        raise ValueError(msg)

    return {
        "timestamp": _utc_now_iso(),
        "reviewer": reviewer,
        "verdict": verdict,
        "scope": scope,
        "commit_sha": commit_sha,
        "note": note,
    }


def append_signoff(audit_log: Path, record: dict[str, str]) -> None:
    """Append one validated sign-off record as a single JSONL line.

    Args:
        audit_log: Target JSONL file path for sign-off audit records.
        record: Validated sign-off dictionary to persist.
    """
    audit_log.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=True, sort_keys=True) + "\n"
    with audit_log.open("a", encoding="utf-8") as handle:
        handle.write(line)
        handle.flush()


def load_recent_signoffs(
    audit_log: Path,
    *,
    limit: int = MAX_RECENT_AUDIT_ENTRIES,
) -> list[SignoffEntry]:
    """Read recent sign-off entries from the JSONL audit log fail-closed.

    Args:
        audit_log: Path to the JSONL audit log file.
        limit: Maximum number of most recent entries to return.

    Returns:
        List of SignoffEntry objects ordered newest-first.
    """
    if limit <= 0 or not audit_log.is_file():
        return []
    try:
        lines = [
            line
            for line in audit_log.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    except (OSError, UnicodeDecodeError):
        return [
            SignoffEntry(
                timestamp="-",
                reviewer="-",
                verdict="INVALID",
                scope="-",
                commit_sha="",
                note="Audit log could not be read",
                invalid=True,
            )
        ]

    entries: list[SignoffEntry] = []
    for raw_line in reversed(lines[-limit:]):
        try:
            obj = json.loads(raw_line)
        except json.JSONDecodeError:
            entries.append(
                SignoffEntry(
                    timestamp="-",
                    reviewer="-",
                    verdict="INVALID",
                    scope="-",
                    commit_sha="",
                    note="Corrupt JSONL entry",
                    invalid=True,
                )
            )
            continue
        if not isinstance(obj, dict):
            entries.append(
                SignoffEntry(
                    timestamp="-",
                    reviewer="-",
                    verdict="INVALID",
                    scope="-",
                    commit_sha="",
                    note="Non-object JSONL entry",
                    invalid=True,
                )
            )
            continue
        entries.append(
            SignoffEntry(
                timestamp=str(obj.get("timestamp", "-")),
                reviewer=str(obj.get("reviewer", "-")),
                verdict=str(obj.get("verdict", "-")),
                scope=str(obj.get("scope", "-")),
                commit_sha=str(obj.get("commit_sha", "")),
                note=str(obj.get("note", "")),
            )
        )
    return entries


def _esc(value: object) -> str:
    """HTML-escape any dynamic value including quotes."""
    return html.escape(str(value), quote=True)


def render_dashboard_html(
    reports: Sequence[ReportRow],
    signoffs: Sequence[SignoffEntry],
) -> str:
    """Render the self-contained zero-CDN HTML dashboard page.

    Args:
        reports: Validated and fail-closed ReportRow items from reports_dir.
        signoffs: Recent SignoffEntry items loaded from the JSONL audit log.

    Returns:
        Complete UTF-8 HTML document with all dynamic values escaped.
    """
    if not reports:
        report_rows_html = (
            '<tr><td colspan="7">'
            '<span class="badge badge-nodata">NO_DATA</span> '
            "No JSON domain reports found in reports directory."
            "</td></tr>"
        )
    else:
        row_parts: list[str] = []
        for row in reports:
            status_cls = f"badge-{row.status.lower()}"
            detail = (
                f" ({_esc(row.error)})" if row.status == "INVALID" else ""
            )
            row_parts.append(
                "<tr>"
                f"<td>{_esc(row.filename)}</td>"
                f"<td>{_esc(row.repo)}</td>"
                f"<td>{_esc(row.domain)}</td>"
                f"<td>{_esc(row.schema_version)}</td>"
                f'<td><span class="badge {status_cls}">'
                f"{_esc(row.status)}</span>{detail}</td>"
                f"<td><code>{_esc(row.metrics_text)}</code></td>"
                f"<td>{row.alert_count}</td>"
                "</tr>"
            )
        report_rows_html = "\n".join(row_parts)

    if not signoffs:
        audit_rows_html = (
            '<tr><td colspan="6">'
            "No UAT sign-off entries recorded yet."
            "</td></tr>"
        )
    else:
        audit_parts: list[str] = []
        for entry in signoffs:
            # INVARIANT: Allowlist CSS class token against tampered JSONL data.
            verdict_token = (
                entry.verdict.lower()
                if entry.verdict in ALLOWED_VERDICTS
                else "invalid"
            )
            verdict_cls = f"badge-{verdict_token}"
            audit_parts.append(
                "<tr>"
                f"<td>{_esc(entry.timestamp)}</td>"
                f"<td>{_esc(entry.reviewer)}</td>"
                f'<td><span class="badge {verdict_cls}">'
                f"{_esc(entry.verdict)}</span></td>"
                f"<td>{_esc(entry.scope)}</td>"
                f"<td><code>{_esc(entry.commit_sha)}</code></td>"
                f"<td>{_esc(entry.note)}</td>"
                "</tr>"
            )
        audit_rows_html = "\n".join(audit_parts)

    css = (
        "body{font-family:system-ui,sans-serif;margin:1.5rem;color:#1f2937;}"
        "table{border-collapse:collapse;width:100%;margin-bottom:1.5rem;}"
        "th,td{border:1px solid #d1d5db;padding:.5rem;text-align:left;}"
        "th{background:#f3f4f6;}"
        "code{font-family:monospace;font-size:.9rem;word-break:break-all;}"
        ".badge{padding:.15rem .45rem;border-radius:4px;font-weight:600;}"
        ".badge-ok,.badge-approved{background:#dcfce7;color:#166534;}"
        ".badge-warn,.badge-hold{background:#fef9c3;color:#854d0e;}"
        ".badge-error,.badge-rejected,.badge-invalid"
        "{background:#fee2e2;color:#991b1b;}"
        ".badge-nodata{background:#e5e7eb;color:#374151;}"
        "form{display:grid;gap:.6rem;max-width:34rem;margin-bottom:1.5rem;}"
        "label{display:grid;gap:.2rem;font-weight:600;}"
        "input,select,textarea{padding:.4rem;border:1px solid #9ca3af;}"
        "button{width:fit-content;padding:.5rem 1rem;cursor:pointer;}"
    )

    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        "<title>Cluster Rollup &amp; HITL UAT Sign-Off Dashboard</title>\n"
        f"<style>{css}</style>\n"
        "</head>\n"
        "<body>\n"
        "<h1>Cluster Rollup &amp; HITL UAT Sign-Off Dashboard</h1>\n"
        "<p>Read-only ClusterDomainReport v1.0.0 snapshots "
        "(lock-free, offline, 127.0.0.1).</p>\n"
        "<h2>Domain Reports</h2>\n"
        "<table>\n"
        "<thead><tr>"
        "<th>File</th><th>Repo</th><th>Domain</th>"
        "<th>Schema</th><th>Status</th><th>Metrics</th><th>Alerts</th>"
        "</tr></thead>\n"
        f"<tbody>\n{report_rows_html}\n</tbody>\n"
        "</table>\n"
        "<h2>HITL UAT Sign-Off</h2>\n"
        '<form method="post" action="/uat/signoff">\n'
        '<label>Reviewer<input name="reviewer" required></label>\n'
        '<label>Verdict<select name="verdict">'
        '<option value="APPROVED">APPROVED</option>'
        '<option value="HOLD">HOLD</option>'
        '<option value="REJECTED">REJECTED</option>'
        "</select></label>\n"
        '<label>Scope<input name="scope" required></label>\n'
        '<label>Commit SHA (optional)'
        '<input name="commit_sha"></label>\n'
        '<label>Note (optional)'
        '<textarea name="note" rows="3"></textarea></label>\n'
        '<button type="submit">Record Sign-Off</button>\n'
        "</form>\n"
        "<h2>Recent UAT Sign-Off Audit Log</h2>\n"
        "<table>\n"
        "<thead><tr>"
        "<th>Timestamp (UTC)</th><th>Reviewer</th><th>Verdict</th>"
        "<th>Scope</th><th>Commit SHA</th><th>Note</th>"
        "</tr></thead>\n"
        f"<tbody>\n{audit_rows_html}\n</tbody>\n"
        "</table>\n"
        "</body>\n"
        "</html>\n"
    )


def _parse_post_payload(
    content_type: str, body: bytes
) -> dict[str, object]:
    """Decode form-urlencoded or JSON POST body into a field dict."""
    try:
        text = body.decode("utf-8")
    except UnicodeDecodeError as exc:
        msg = "Request body must be valid UTF-8"
        raise ValueError(msg) from exc

    media_type = content_type.split(";", maxsplit=1)[0].strip().lower()
    if media_type == "application/json":
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError as exc:
            msg = "Malformed JSON body"
            raise ValueError(msg) from exc
        if not isinstance(parsed, dict):
            msg = "JSON body must be an object"
            raise ValueError(msg)
        return {str(k): v for k, v in parsed.items()}

    if media_type in ("", "application/x-www-form-urlencoded"):
        qs = parse_qs(text, keep_blank_values=True, strict_parsing=False)
        result: dict[str, object] = {}
        for key, values in qs.items():
            # INVARIANT: Reject duplicate form keys to prevent HPP ambiguity.
            if len(values) != 1:
                msg = f"Duplicate form field rejected: {key!r}"
                raise ValueError(msg)
            result[key] = values[0]
        return result

    msg = f"Unsupported Content-Type: {media_type!r}"
    raise ValueError(msg)


class UatDashboardServer(ThreadingHTTPServer):
    """Loopback-only ThreadingHTTPServer holding dashboard configuration."""

    allow_reuse_address = True
    daemon_threads = True

    def __init__(
        self,
        server_address: tuple[str, int],
        reports_dir: Path,
        audit_log: Path,
    ) -> None:
        """Initialize the loopback HTTP server with report and log paths.

        Args:
            server_address: (host, port) tuple; host must be 127.0.0.1.
            reports_dir: Read-only directory containing JSON domain reports.
            audit_log: Append-only JSONL file path for HITL UAT sign-offs.
        """
        # INVARIANT: Never bind outside loopback 127.0.0.1.
        if server_address[0] != BIND_HOST:
            msg = f"Refusing non-loopback bind host: {server_address[0]!r}"
            raise ValueError(msg)
        self.reports_dir: Path = reports_dir
        self.audit_log: Path = audit_log
        self.audit_lock: Lock = Lock()
        super().__init__(server_address, UatDashboardHandler)


class UatDashboardHandler(BaseHTTPRequestHandler):
    """HTTP request handler serving GET / and POST /uat/signoff."""

    def _app_server(self) -> UatDashboardServer:
        """Return typed UatDashboardServer instance."""
        if not isinstance(self.server, UatDashboardServer):
            msg = "Handler requires UatDashboardServer"
            raise TypeError(msg)
        return self.server

    def _send_bytes(
        self,
        status: HTTPStatus,
        body: bytes,
        content_type: str,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        """Write an HTTP response with security headers and exact length."""
        self.send_response(int(status))
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        if extra_headers:
            for name, value in extra_headers.items():
                self.send_header(name, value)
        self.end_headers()
        if body:
            self.wfile.write(body)

    def do_GET(self) -> None:
        """Handle GET / by rendering read-only reports and audit log."""
        path = urlsplit(self.path).path
        if path != "/":
            self._send_bytes(
                HTTPStatus.NOT_FOUND,
                b"Not Found\n",
                "text/plain; charset=utf-8",
            )
            return

        srv = self._app_server()
        reports = load_domain_reports(srv.reports_dir)
        signoffs = load_recent_signoffs(srv.audit_log)
        page = render_dashboard_html(reports, signoffs).encode("utf-8")
        self._send_bytes(
            HTTPStatus.OK,
            page,
            "text/html; charset=utf-8",
        )

    def do_POST(self) -> None:
        """Handle POST /uat/signoff with strict validation and JSONL append."""
        path = urlsplit(self.path).path
        if path != "/uat/signoff":
            self._send_bytes(
                HTTPStatus.NOT_FOUND,
                b"Not Found\n",
                "text/plain; charset=utf-8",
            )
            return

        raw_len = self.headers.get("Content-Length")
        if raw_len is None:
            self._send_bytes(
                HTTPStatus.BAD_REQUEST,
                b"Missing Content-Length header\n",
                "text/plain; charset=utf-8",
            )
            return
        try:
            content_length = int(raw_len)
        except ValueError:
            self._send_bytes(
                HTTPStatus.BAD_REQUEST,
                b"Invalid Content-Length header\n",
                "text/plain; charset=utf-8",
            )
            return
        if content_length < 0 or content_length > MAX_BODY_BYTES:
            self._send_bytes(
                HTTPStatus.BAD_REQUEST,
                b"Request body size out of bounds\n",
                "text/plain; charset=utf-8",
            )
            return

        body = self.rfile.read(content_length)
        content_type = self.headers.get("Content-Type", "")
        try:
            payload = _parse_post_payload(content_type, body)
            record = validate_signoff_payload(payload)
        except (TypeError, ValueError) as exc:
            self._send_bytes(
                HTTPStatus.BAD_REQUEST,
                f"Bad Request: {exc}\n".encode(),
                "text/plain; charset=utf-8",
            )
            return

        srv = self._app_server()
        with srv.audit_lock:
            append_signoff(srv.audit_log, record)

        self._send_bytes(
            HTTPStatus.SEE_OTHER,
            b"",
            "text/plain; charset=utf-8",
            extra_headers={"Location": "/"},
        )

    def log_message(self, format: str, *args: object) -> None:
        """Suppress default stderr access logging during headless runs."""
        _ = (format, args)


def create_server(
    reports_dir: Path,
    audit_log: Path,
    *,
    port: int = 0,
) -> UatDashboardServer:
    """Create a loopback-bound UatDashboardServer instance.

    Args:
        reports_dir: Directory containing ClusterDomainReport *.json files.
        audit_log: Target JSONL file path for HITL UAT sign-off records.
        port: TCP port on 127.0.0.1 (0 selects an ephemeral port).

    Returns:
        Configured UatDashboardServer ready for serve_forever().

    Raises:
        ValueError: If port is outside 0..65535.
    """
    if not (0 <= port <= 65_535):
        msg = f"Port must be between 0 and 65535, got {port}"
        raise ValueError(msg)
    return UatDashboardServer((BIND_HOST, port), reports_dir, audit_log)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint serving the loopback UAT sign-off dashboard.

    Args:
        argv: Optional CLI argument list; defaults to sys.argv when None.

    Returns:
        Exit code 0 on clean shutdown, 1 on startup error.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Serve read-only ClusterDomainReport dashboard and UAT sign-off."
        )
    )
    parser.add_argument(
        "--reports-dir",
        type=Path,
        required=True,
        help="Read-only directory containing ClusterDomainReport *.json files.",
    )
    parser.add_argument(
        "--audit-log",
        type=Path,
        required=True,
        help="JSONL audit log path for HITL UAT sign-off records.",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8080,
        help="TCP port on 127.0.0.1 (default: 8080; 0 for ephemeral).",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        server = create_server(
            args.reports_dir, args.audit_log, port=args.port
        )
    except (OSError, ValueError) as exc:
        print(f"[uat_dashboard] ERROR: {exc}", file=sys.stderr)
        return 1

    bound_port = server.server_address[1]
    print(
        f"[uat_dashboard] Serving http://{BIND_HOST}:{bound_port}/",
        file=sys.stderr,
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
