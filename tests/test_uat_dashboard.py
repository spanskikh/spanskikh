"""Offline tests for spanskikh/scripts/uat_dashboard.py (FEAT-034)."""

from __future__ import annotations

import ast
import http.client
import importlib
import json
import re
import sys
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any
from urllib.parse import urlencode

import pytest

HUB_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = HUB_ROOT / "scripts"
DASHBOARD_SCRIPT = SCRIPTS_DIR / "uat_dashboard.py"

_ISO_UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
_HOST_HOME_RE = re.compile("/" + "home/" + r"[A-Za-z0-9._-]+")
_HOST_USERS_RE = re.compile("/" + "Users/" + r"[A-Za-z0-9._-]+")
_CYRILLIC_RE = re.compile(r"[\u0400-\u04FF]")
_PLACEHOLDER_RE = re.compile(r"\b(?:TO" + r"DO|FI" + r"XME|TB" + r"D)\b")


def _load_dashboard() -> Any:
    """Import spanskikh/scripts/uat_dashboard.py dynamically."""
    scripts_str = str(SCRIPTS_DIR)
    if scripts_str not in sys.path:
        sys.path.insert(0, scripts_str)
    return importlib.import_module("uat_dashboard")


@contextmanager
def _running_server(
    reports_dir: Path, audit_log: Path
) -> Iterator[tuple[str, int]]:
    """Start UatDashboardServer on 127.0.0.1 ephemeral port 0."""
    mod = _load_dashboard()
    server = mod.create_server(reports_dir, audit_log, port=0)
    host, port = server.server_address[:2]
    thread = threading.Thread(
        target=server.serve_forever,
        kwargs={"poll_interval": 0.05},
        daemon=True,
    )
    thread.start()
    try:
        yield (str(host), int(port))
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5.0)


def _http_request(
    host: str,
    port: int,
    method: str,
    path: str,
    *,
    body: bytes | None = None,
    headers: dict[str, str] | None = None,
) -> tuple[int, dict[str, str], str]:
    """Execute one HTTP request without auto-following redirects."""
    conn = http.client.HTTPConnection(host, port, timeout=5.0)
    try:
        req_headers = dict(headers or {})
        if body is not None and "Content-Length" not in req_headers:
            req_headers["Content-Length"] = str(len(body))
        conn.request(method, path, body=body, headers=req_headers)
        resp = conn.getresponse()
        resp_body = resp.read().decode("utf-8")
        resp_headers = {k.lower(): v for k, v in resp.getheaders()}
        return resp.status, resp_headers, resp_body
    finally:
        conn.close()


def _valid_report(
    repo: str,
    domain: str,
    *,
    status: str = "OK",
    metrics: dict[str, object] | None = None,
    alerts: list[str] | None = None,
) -> dict[str, object]:
    """Build a valid ClusterDomainReport v1.0.0 dict."""
    return {
        "schema_version": "1.0.0",
        "repo": repo,
        "domain": domain,
        "generated_at_utc": "2026-12-18T12:00:00Z",
        "status": status,
        "metrics": metrics if metrics is not None else {"total_runs": 4},
        "alerts": alerts if alerts is not None else [],
    }


def test_uat_dashboard_stdlib_only_and_hygiene_clean() -> None:
    """Verify scripts/uat_dashboard.py uses stdlib only and passes hygiene."""
    source = DASHBOARD_SCRIPT.read_text(encoding="utf-8")
    tree = ast.parse(source)
    stdlib_names = sys.stdlib_module_names

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top_pkg = alias.name.split(".", maxsplit=1)[0]
                assert top_pkg in stdlib_names, f"Non-stdlib import: {top_pkg}"
                assert top_pkg not in {"duckdb", "sandbox_init"}
        elif isinstance(node, ast.ImportFrom) and node.module:
            top_pkg = node.module.split(".", maxsplit=1)[0]
            assert top_pkg in stdlib_names, f"Non-stdlib import: {top_pkg}"
            assert top_pkg not in {"duckdb", "sandbox_init"}

    assert _HOST_HOME_RE.search(source) is None
    assert _HOST_USERS_RE.search(source) is None
    assert _CYRILLIC_RE.search(source) is None
    assert _PLACEHOLDER_RE.search(source) is None


def test_server_binds_strictly_to_loopback_and_rejects_bad_hosts(
    tmp_path: Path,
) -> None:
    """Verify server binds to 127.0.0.1 ephemeral port and rejects 0.0.0.0."""
    mod = _load_dashboard()
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "audit.jsonl"

    with _running_server(reports_dir, audit_log) as (host, port):
        assert host == "127.0.0.1"
        assert port > 0

    with pytest.raises(ValueError, match="non-loopback"):
        mod.UatDashboardServer(("0.0.0.0", 0), reports_dir, audit_log)

    with pytest.raises(ValueError, match="Port"):
        mod.create_server(reports_dir, audit_log, port=70_000)


def test_get_root_empty_reports_dir_renders_no_data_zero_cdn(
    tmp_path: Path,
) -> None:
    """Verify GET / returns 200 HTML with NO_DATA and zero external URLs."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "audit.jsonl"

    with _running_server(reports_dir, audit_log) as (host, port):
        status, headers, body = _http_request(host, port, "GET", "/")

    assert status == 200
    assert headers["content-type"] == "text/html; charset=utf-8"
    assert "NO_DATA" in body
    assert "http://" not in body
    assert "https://" not in body
    assert "<script" not in body.lower()


def test_get_root_renders_valid_reports_and_ignores_duckdb_files(
    tmp_path: Path,
) -> None:
    """Verify GET / renders v1.0.0 reports read-only without touching DuckDB."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "audit.jsonl"

    (reports_dir / "01_sandbox.json").write_text(
        json.dumps(
            _valid_report(
                "sandbox-init",
                "sdlc_telemetry",
                status="OK",
                metrics={"total_runs": 12, "failed_runs": 0},
                alerts=[],
            )
        ),
        encoding="utf-8",
    )
    (reports_dir / "02_fin.json").write_text(
        json.dumps(
            _valid_report(
                "fin-ops",
                "fin_lob_threshold_trading",
                status="WARN",
                metrics={"fill_ratio": 0.95},
                alerts=["DRAWDOWN_NEAR_CAP", "LATENCY_SPIKE"],
            )
        ),
        encoding="utf-8",
    )
    # NOTE: Non-JSON DuckDB sentinel proves directory scan never touches DBs.
    duckdb_sentinel = reports_dir / "product.duckdb"
    sentinel_bytes = b"NOT_A_REAL_DUCKDB_DO_NOT_OPEN"
    duckdb_sentinel.write_bytes(sentinel_bytes)

    with _running_server(reports_dir, audit_log) as (host, port):
        status, headers, body = _http_request(host, port, "GET", "/")

    assert status == 200
    assert headers["content-type"] == "text/html; charset=utf-8"
    assert "NO_DATA" not in body
    assert "sdlc_telemetry" in body
    assert "fin_lob_threshold_trading" in body
    assert "1.0.0" in body
    assert "OK" in body
    assert "WARN" in body
    assert "total_runs" in body
    assert "<td>2</td>" in body
    assert "<td>0</td>" in body
    assert duckdb_sentinel.read_bytes() == sentinel_bytes


def test_get_root_fail_closed_on_corrupt_json_and_schema_mismatch(
    tmp_path: Path,
) -> None:
    """Verify corrupt JSON and schema_version mismatch render INVALID."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "audit.jsonl"

    (reports_dir / "01_corrupt.json").write_text(
        "{not valid json", encoding="utf-8"
    )
    bad_ver = _valid_report("abstract-ops", "pqc_eu_ai_act_posture")
    bad_ver["schema_version"] = "2.0.0"
    (reports_dir / "02_bad_version.json").write_text(
        json.dumps(bad_ver), encoding="utf-8"
    )
    (reports_dir / "03_list.json").write_text("[1, 2, 3]", encoding="utf-8")
    (reports_dir / "04_valid.json").write_text(
        json.dumps(_valid_report("telemetry-ops", "telemetry_bitemporal")),
        encoding="utf-8",
    )

    with _running_server(reports_dir, audit_log) as (host, port):
        status, _, body = _http_request(host, port, "GET", "/")

    assert status == 200
    assert body.count(">INVALID<") == 3
    assert "01_corrupt.json" in body
    assert "02_bad_version.json" in body
    assert "03_list.json" in body
    assert "telemetry_bitemporal" in body


def test_post_signoff_appends_jsonl_and_redirects_then_displays(
    tmp_path: Path,
) -> None:
    """Verify valid POST /uat/signoff appends JSONL with UTC ts and 303."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "logs" / "uat_signoff.jsonl"

    form_body = urlencode(
        {
            "reviewer": "alice",
            "verdict": "APPROVED",
            "scope": "spanskikh v1.5.0 cluster rollup",
            "commit_sha": "c855eca",
            "note": "All 7 domain reports verified.",
        }
    ).encode("utf-8")
    json_body = json.dumps(
        {
            "reviewer": "bob",
            "verdict": "HOLD",
            "scope": "fin-ops replay check",
        }
    ).encode("utf-8")

    with _running_server(reports_dir, audit_log) as (host, port):
        st1, hdr1, _ = _http_request(
            host,
            port,
            "POST",
            "/uat/signoff",
            body=form_body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        st2, hdr2, _ = _http_request(
            host,
            port,
            "POST",
            "/uat/signoff",
            body=json_body,
            headers={"Content-Type": "application/json"},
        )
        st_get, _, page = _http_request(host, port, "GET", "/")

    assert st1 == 303
    assert hdr1["location"] == "/"
    assert st2 == 303
    assert hdr2["location"] == "/"
    assert st_get == 200

    lines = audit_log.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2

    rec1 = json.loads(lines[0])
    assert _ISO_UTC_RE.fullmatch(rec1["timestamp"]) is not None
    assert rec1["reviewer"] == "alice"
    assert rec1["verdict"] == "APPROVED"
    assert rec1["scope"] == "spanskikh v1.5.0 cluster rollup"
    assert rec1["commit_sha"] == "c855eca"
    assert rec1["note"] == "All 7 domain reports verified."

    rec2 = json.loads(lines[1])
    assert _ISO_UTC_RE.fullmatch(rec2["timestamp"]) is not None
    assert rec2["reviewer"] == "bob"
    assert rec2["verdict"] == "HOLD"
    assert rec2["scope"] == "fin-ops replay check"
    assert rec2["commit_sha"] == ""
    assert rec2["note"] == ""

    assert "alice" in page
    assert "c855eca" in page
    assert "bob" in page
    assert "fin-ops replay check" in page


@pytest.mark.parametrize(
    "bad_form",
    [
        {
            "reviewer": "alice",
            "verdict": "APPROVED",
            "scope": "v1.5.0",
            "extra_field": "unexpected",
        },
        {
            "reviewer": "alice",
            "verdict": "APPROVED",
            "scope": "v1.5.0",
            "timestamp": "2026-01-01T00:00:00Z",
        },
        {"reviewer": "   ", "verdict": "APPROVED", "scope": "v1.5.0"},
        {"reviewer": "alice", "verdict": "APPROVED", "scope": ""},
        {"reviewer": "alice", "verdict": "MAYBE", "scope": "v1.5.0"},
        {"reviewer": "alice", "verdict": "approved", "scope": "v1.5.0"},
        {
            "reviewer": "alice",
            "verdict": "REJECTED",
            "scope": "v1.5.0",
            "commit_sha": "not-a-hex-sha",
        },
    ],
)
def test_post_signoff_rejects_invalid_and_extra_fields_without_writing(
    tmp_path: Path,
    bad_form: dict[str, str],
) -> None:
    """Verify invalid values and unknown fields return 400 and write nothing."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "audit.jsonl"

    body = urlencode(bad_form).encode("utf-8")
    with _running_server(reports_dir, audit_log) as (host, port):
        status, _, resp_text = _http_request(
            host,
            port,
            "POST",
            "/uat/signoff",
            body=body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

    assert status == 400
    assert "Bad Request" in resp_text
    assert not audit_log.exists()


def test_html_escaping_prevents_xss_in_notes_reports_and_audit_log(
    tmp_path: Path,
) -> None:
    """Verify dynamic values from notes, reports, and JSONL are HTML-escaped."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "audit.jsonl"

    (reports_dir / "xss.json").write_text(
        json.dumps(
            _valid_report(
                "<repo>",
                "<script>alert('domain')</script>",
                metrics={"k": '<img src=x onerror="alert(1)">'},
            )
        ),
        encoding="utf-8",
    )

    form_body = urlencode(
        {
            "reviewer": "<b>alice</b>",
            "verdict": "REJECTED",
            "scope": "<svg/onload=alert(1)>",
            "note": '<script>alert("xss")</script>',
        }
    ).encode("utf-8")

    with _running_server(reports_dir, audit_log) as (host, port):
        st_post, _, _ = _http_request(
            host,
            port,
            "POST",
            "/uat/signoff",
            body=form_body,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
        assert st_post == 303

        # NOTE: Append a tampered JSONL line and a corrupt line to test safety.
        tampered = json.dumps(
            {
                "timestamp": "2026-12-18T12:30:00Z",
                "reviewer": "eve",
                "verdict": '"><script>alert(2)</script>',
                "scope": "tamper",
                "commit_sha": "",
                "note": "tampered verdict",
            }
        )
        with audit_log.open("a", encoding="utf-8") as handle:
            handle.write(tampered + "\n")
            handle.write("{corrupt-jsonl-line\n")

        st_get, _, page = _http_request(host, port, "GET", "/")

    assert st_get == 200
    assert "<script>" not in page
    assert "<svg/onload" not in page
    assert "<img src=x" not in page
    assert "&lt;script&gt;alert(&quot;xss&quot;)&lt;/script&gt;" in page
    assert "&lt;b&gt;alice&lt;/b&gt;" in page
    assert "Corrupt JSONL entry" in page


def test_unknown_routes_return_404(tmp_path: Path) -> None:
    """Verify unknown GET and POST routes return 404 Not Found."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "audit.jsonl"

    with _running_server(reports_dir, audit_log) as (host, port):
        st_get, _, _ = _http_request(host, port, "GET", "/nonexistent")
        st_post, _, _ = _http_request(
            host,
            port,
            "POST",
            "/other",
            body=b"a=1",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

    assert st_get == 404
    assert st_post == 404


def test_post_signoff_rejects_non_string_json_field(tmp_path: Path) -> None:
    """Verify non-string JSON field values return 400 and write nothing."""
    reports_dir = tmp_path / "reports"
    reports_dir.mkdir()
    audit_log = tmp_path / "audit.jsonl"

    body = json.dumps(
        {"reviewer": 123, "verdict": "APPROVED", "scope": "v1.5.0"}
    ).encode("utf-8")
    with _running_server(reports_dir, audit_log) as (host, port):
        status, _, resp_text = _http_request(
            host,
            port,
            "POST",
            "/uat/signoff",
            body=body,
            headers={"Content-Type": "application/json"},
        )

    assert status == 400
    assert "Bad Request" in resp_text
    assert not audit_log.exists()
