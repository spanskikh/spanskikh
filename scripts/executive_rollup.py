"""Lock-free Python stdlib executive rollup aggregator across domain reports."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path

EXPECTED_REPOS: tuple[str, ...] = (
    "sandbox-init",
    "telemetry-ops",
    "abstract-ops",
)
ALL_CLUSTER_REPOS: tuple[str, ...] = (
    "sandbox-init",
    "telemetry-ops",
    "abstract-ops",
    "logistics-ops",
    "interview-ops",
    "hostel-ops",
    "fin-ops",
)
_REQUIRED_KEYS: frozenset[str] = frozenset(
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
_ALLOWED_STATUSES: frozenset[str] = frozenset({"OK", "WARN", "ERROR"})


def _utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 Z format."""
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _coerce_metrics(value: object) -> dict[str, object]:
    """Validate and copy metrics dict, raising ValueError on invalid types."""
    if isinstance(value, dict):
        return {str(k): v for k, v in value.items()}
    msg = "Report metrics must be a dict"
    raise ValueError(msg)


def _validate_report(
    report: dict[str, object],
) -> tuple[str, str, str, str, dict[str, object], list[str]]:
    """Validate a single ClusterDomainReport v1.0.0 dictionary fail-closed."""
    is_dict = isinstance(report, dict)
    if not is_dict:
        msg = "Each domain report must be a dict"
        raise ValueError(msg)

    keys = set(report.keys())
    if keys != _REQUIRED_KEYS:
        missing = sorted(_REQUIRED_KEYS - keys)
        extra = sorted(keys - _REQUIRED_KEYS)
        msg = f"Invalid report keys (missing={missing}, extra={extra})"
        raise ValueError(msg)

    if report["schema_version"] != "1.0.0":
        msg = f"Unsupported schema_version: {report['schema_version']!r}"
        raise ValueError(msg)

    repo = report["repo"]
    domain = report["domain"]
    generated_at = report["generated_at_utc"]
    status = report["status"]
    metrics = report["metrics"]
    alerts = report["alerts"]

    if not isinstance(repo, str) or not repo.strip():
        msg = "Report repo must be a non-empty string"
        raise ValueError(msg)
    if not isinstance(domain, str) or not domain.strip():
        msg = "Report domain must be a non-empty string"
        raise ValueError(msg)
    if not isinstance(generated_at, str) or not generated_at.strip():
        msg = "Report generated_at_utc must be a non-empty string"
        raise ValueError(msg)
    if not isinstance(status, str) or status not in _ALLOWED_STATUSES:
        msg = f"Invalid report status: {status!r}"
        raise ValueError(msg)
    metrics_map = _coerce_metrics(metrics)
    if not isinstance(alerts, list) or not all(
        isinstance(item, str) for item in alerts
    ):
        msg = "Report alerts must be a list of strings"
        raise ValueError(msg)

    return (
        repo.strip(),
        domain.strip(),
        generated_at.strip(),
        status,
        metrics_map,
        list(alerts),
    )


def build_executive_rollup(
    reports: list[dict[str, object]],
    *,
    expected_repos: Sequence[str] = EXPECTED_REPOS,
) -> dict[str, object]:
    """Validate and aggregate domain report dicts without DuckDB locks.

    Args:
        reports: List of ClusterDomainReport v1.0.0 dictionaries.
        expected_repos: Ordered repositories expected in a complete rollup.

    Returns:
        Deterministic executive rollup summary dictionary.

    Raises:
        ValueError: If any report is malformed or a repo appears twice.
    """
    reports_is_list = isinstance(reports, list)
    if not reports_is_list:
        msg = "reports must be a list of dicts"
        raise ValueError(msg)

    repo_statuses: dict[str, str] = {}
    alerts_by_repo: dict[str, list[str]] = {}
    all_alerts: list[str] = []
    domains: dict[str, dict[str, object]] = {}

    for raw in reports:
        repo, domain, gen_at, status, metrics, alerts = _validate_report(raw)
        if repo in repo_statuses:
            msg = f"Duplicate domain report for repo {repo!r}"
            raise ValueError(msg)
        repo_statuses[repo] = status
        alerts_by_repo[repo] = list(alerts)
        all_alerts.extend(alerts)
        domains[repo] = {
            "domain": domain,
            "status": status,
            "generated_at_utc": gen_at,
            "metrics": metrics,
        }

    missing_repos = [
        repo_name for repo_name in expected_repos if repo_name not in repo_statuses
    ]
    for missing_repo in missing_repos:
        alert_msg = f"MISSING_DOMAIN_REPORT:{missing_repo}"
        alerts_by_repo[missing_repo] = [alert_msg]
        all_alerts.append(alert_msg)

    statuses = set(repo_statuses.values())
    if "ERROR" in statuses:
        overall_status = "ERROR"
        readiness_posture = "BLOCKED"
    elif "WARN" in statuses or missing_repos:
        overall_status = "WARN"
        readiness_posture = "DEGRADED"
    else:
        overall_status = "OK"
        readiness_posture = "READY"

    return {
        "schema_version": "1.0.0",
        "generated_at_utc": _utc_now_iso(),
        "overall_status": overall_status,
        "readiness_posture": readiness_posture,
        "repo_count": len(repo_statuses),
        "missing_repos": missing_repos,
        "repo_statuses": repo_statuses,
        "total_alerts": len(all_alerts),
        "alerts_by_repo": alerts_by_repo,
        "alerts": all_alerts,
        "domains": domains,
    }


def _load_reports_from_file(path: Path) -> list[dict[str, object]]:
    """Read one JSON report dict or list of dicts from disk."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return [data]
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]
    msg = f"Unsupported JSON payload in {path}"
    raise ValueError(msg)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint aggregating domain report JSON files into a rollup.

    Args:
        argv: Optional CLI argument list; defaults to sys.argv when None.

    Returns:
        Exit code 0 on valid rollup generation, 1 on validation or I/O error.
    """
    parser = argparse.ArgumentParser(
        description="Aggregate cluster ClusterDomainReport JSON payloads."
    )
    parser.add_argument(
        "--input",
        action="append",
        required=True,
        dest="inputs",
        help="Path to a ClusterDomainReport JSON file (repeatable).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional output path for the rollup JSON summary.",
    )
    parser.add_argument(
        "--all-cluster",
        action="store_true",
        default=False,
        help="Expect all 7 product repos (ALL_CLUSTER_REPOS).",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)

    expected = ALL_CLUSTER_REPOS if args.all_cluster else EXPECTED_REPOS
    reports: list[dict[str, object]] = []
    try:
        for raw_in in args.inputs:
            reports.extend(_load_reports_from_file(Path(raw_in)))
        rollup = build_executive_rollup(reports, expected_repos=expected)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"[executive_rollup] ERROR: {exc}", file=sys.stderr)
        return 1

    rendered = json.dumps(rollup, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
