"""Red-phase tests for CR-053 6-repo executive rollup (AC-07, AC-08)."""

from __future__ import annotations

import ast
import importlib
import json
import sys
from pathlib import Path
from typing import Any

import pytest

HUB_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = HUB_ROOT / "scripts"
ROLLUP_SCRIPT = SCRIPTS_DIR / "executive_rollup.py"

_CR052_DEFAULT_REPOS: tuple[str, ...] = (
    "sandbox-init",
    "telemetry-ops",
    "abstract-ops",
)
_ALL_SEVEN_REPOS: tuple[str, ...] = (
    "sandbox-init",
    "telemetry-ops",
    "abstract-ops",
    "logistics-ops",
    "interview-ops",
    "hostel-ops",
    "fin-ops",
)


def _load_executive_rollup() -> Any:
    """Import spanskikh/scripts/executive_rollup.py dynamically."""
    scripts_str = str(SCRIPTS_DIR)
    if scripts_str not in sys.path:
        sys.path.insert(0, scripts_str)
    return importlib.import_module("executive_rollup")


def _seven_cluster_reports() -> list[dict[str, object]]:
    """Return 7 valid ClusterDomainReport v1.0.0 dicts for all repos."""
    return [
        {
            "schema_version": "1.0.0",
            "repo": "sandbox-init",
            "domain": "sdlc_telemetry",
            "generated_at_utc": "2026-12-18T09:30:00Z",
            "status": "OK",
            "metrics": {"total_runs": 4, "failed_runs": 0},
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "telemetry-ops",
            "domain": "telemetry_bitemporal",
            "generated_at_utc": "2026-12-18T09:30:00Z",
            "status": "OK",
            "metrics": {"total_batches": 3, "total_edges": 9},
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "abstract-ops",
            "domain": "pqc_eu_ai_act_posture",
            "generated_at_utc": "2026-12-18T09:30:00Z",
            "status": "OK",
            "metrics": {"pqc_readiness_pct": 100.0},
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "logistics-ops",
            "domain": "logistics_warehouse_expedition",
            "generated_at_utc": "2026-12-18T09:30:00Z",
            "status": "OK",
            "metrics": {
                "warehouse": {"total_skus": 12},
                "expedition_pvz": {"total_parcels": 8},
            },
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "interview-ops",
            "domain": "interview_vacancy_pipeline",
            "generated_at_utc": "2026-12-18T09:30:00Z",
            "status": "OK",
            "metrics": {
                "total_vacancies": 6,
                "umbrella_cv_coverage_pct": 100.0,
            },
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "hostel-ops",
            "domain": "hostel_room_crew",
            "generated_at_utc": "2026-12-18T09:30:00Z",
            "status": "OK",
            "metrics": {
                "total_rooms": 5,
                "bed_utilization_pct": 60.0,
                "cleaning_sla_breaches": 0,
            },
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "fin-ops",
            "domain": "fin_lob_threshold_trading",
            "generated_at_utc": "2026-12-18T09:30:00Z",
            "status": "OK",
            "metrics": {
                "total_pnl_minor": 2000,
                "max_drawdown_bps": 0,
                "fill_ratio": 1.0,
            },
            "alerts": [],
        },
    ]


@pytest.mark.ac("AC-07")
def test_cr052_default_unchanged_and_all_cluster_repos_defined() -> None:
    """Verify 3-repo EXPECTED_REPOS default stays intact alongside 7-repo."""
    mod = _load_executive_rollup()

    # INVARIANT: CR-052 3-repo default remains untouched for compatibility.
    assert tuple(mod.EXPECTED_REPOS) == _CR052_DEFAULT_REPOS
    default_rollup = mod.build_executive_rollup(_seven_cluster_reports()[:3])
    assert default_rollup["overall_status"] == "OK"
    assert default_rollup["readiness_posture"] == "READY"
    assert default_rollup["repo_count"] == 3
    assert default_rollup["missing_repos"] == []

    # INVARIANT: ALL_CLUSTER_REPOS exposes all 7 product repos in order.
    assert tuple(mod.ALL_CLUSTER_REPOS) == _ALL_SEVEN_REPOS


@pytest.mark.ac("AC-07")
def test_build_executive_rollup_seven_healthy_product_repos() -> None:
    """Verify 7-repo rollup with ALL_CLUSTER_REPOS yields OK and READY."""
    mod = _load_executive_rollup()
    rollup = mod.build_executive_rollup(
        _seven_cluster_reports(),
        expected_repos=mod.ALL_CLUSTER_REPOS,
    )

    assert rollup["schema_version"] == "1.0.0"
    assert rollup["overall_status"] == "OK"
    assert rollup["readiness_posture"] == "READY"
    assert rollup["repo_count"] == 7
    assert rollup["missing_repos"] == []
    assert rollup["total_alerts"] == 0
    assert rollup["repo_statuses"] == dict.fromkeys(_ALL_SEVEN_REPOS, "OK")
    domains = rollup["domains"]
    assert domains["logistics-ops"]["domain"] == (
        "logistics_warehouse_expedition"
    )
    assert domains["interview-ops"]["domain"] == "interview_vacancy_pipeline"
    assert domains["hostel-ops"]["domain"] == "hostel_room_crew"
    assert domains["fin-ops"]["domain"] == "fin_lob_threshold_trading"


@pytest.mark.ac("AC-07")
def test_all_cluster_rollup_escalates_warn_and_error_across_seven_repos() -> (
    None
):
    """Verify WARN degrades and ERROR blocks readiness in 7-repo rollup."""
    mod = _load_executive_rollup()

    warn_reports = _seven_cluster_reports()
    warn_reports[5]["status"] = "WARN"
    warn_reports[5]["alerts"] = ["CLEANING_SLA_BREACH:1"]
    warn_rollup = mod.build_executive_rollup(
        warn_reports,
        expected_repos=mod.ALL_CLUSTER_REPOS,
    )
    assert warn_rollup["overall_status"] == "WARN"
    assert warn_rollup["readiness_posture"] == "DEGRADED"
    assert warn_rollup["total_alerts"] == 1
    assert warn_rollup["repo_statuses"]["hostel-ops"] == "WARN"

    err_reports = _seven_cluster_reports()
    err_reports[5]["status"] = "ERROR"
    err_reports[5]["alerts"] = ["CAPACITY_VIOLATION:RM-DRM-999"]
    err_rollup = mod.build_executive_rollup(
        err_reports,
        expected_repos=mod.ALL_CLUSTER_REPOS,
    )
    assert err_rollup["overall_status"] == "ERROR"
    assert err_rollup["readiness_posture"] == "BLOCKED"
    assert err_rollup["total_alerts"] == 1
    assert err_rollup["repo_statuses"]["hostel-ops"] == "ERROR"


@pytest.mark.ac("AC-07")
def test_all_cluster_rollup_flags_missing_repos_fail_closed() -> None:
    """Verify omitting any of the 7 repos flags missing_repos and WARN."""
    mod = _load_executive_rollup()

    three_only = mod.build_executive_rollup(
        _seven_cluster_reports()[:3],
        expected_repos=mod.ALL_CLUSTER_REPOS,
    )
    assert three_only["missing_repos"] == [
        "logistics-ops",
        "interview-ops",
        "hostel-ops",
        "fin-ops",
    ]
    assert three_only["overall_status"] == "WARN"
    assert three_only["readiness_posture"] == "DEGRADED"
    assert "MISSING_DOMAIN_REPORT:fin-ops" in three_only["alerts"]

    six_only = mod.build_executive_rollup(
        _seven_cluster_reports()[:6],
        expected_repos=mod.ALL_CLUSTER_REPOS,
    )
    assert six_only["missing_repos"] == ["fin-ops"]
    assert six_only["overall_status"] == "WARN"
    assert six_only["readiness_posture"] == "DEGRADED"


@pytest.mark.ac("AC-07")
def test_all_cluster_rollup_rejects_duplicate_and_malformed() -> None:
    """Verify duplicate or malformed payloads fail closed with ValueError."""
    mod = _load_executive_rollup()
    reports = _seven_cluster_reports()

    with pytest.raises(ValueError):
        mod.build_executive_rollup(
            [*reports, dict(reports[6])],
            expected_repos=mod.ALL_CLUSTER_REPOS,
        )

    bad = dict(reports[6])
    bad["unexpected_field"] = True
    with pytest.raises(ValueError):
        mod.build_executive_rollup(
            [*reports[:6], bad],
            expected_repos=mod.ALL_CLUSTER_REPOS,
        )


@pytest.mark.ac("AC-07")
def test_all_cluster_cli_flag_and_stdlib_only_ast(tmp_path: Path) -> None:
    """Verify --all-cluster CLI flag and zero DuckDB/sandbox_init AST."""
    mod = _load_executive_rollup()
    in_file = tmp_path / "seven_reports.json"
    out_file = tmp_path / "rollup_out.json"
    in_file.write_text(
        json.dumps(_seven_cluster_reports(), indent=2),
        encoding="utf-8",
    )

    rc = mod.main(
        [
            "--all-cluster",
            "--input",
            str(in_file),
            "--output",
            str(out_file),
        ]
    )
    assert rc == 0
    payload = json.loads(out_file.read_text(encoding="utf-8"))
    assert payload["overall_status"] == "OK"
    assert payload["readiness_posture"] == "READY"
    assert payload["repo_count"] == 7
    assert payload["missing_repos"] == []

    # INVARIANT: executive_rollup.py stays stdlib-only (lock-free).
    tree = ast.parse(ROLLUP_SCRIPT.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert not alias.name.startswith("duckdb")
                assert not alias.name.startswith("sandbox_init")
        elif isinstance(node, ast.ImportFrom) and node.module:
            assert not node.module.startswith("duckdb")
            assert not node.module.startswith("sandbox_init")
