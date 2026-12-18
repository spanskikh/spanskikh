"""Red-phase tests for spanskikh/scripts/executive_rollup.py (CR-052)."""

from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

import pytest

HUB_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = HUB_ROOT / "scripts"
CR052_SPEC = HUB_ROOT / "docs" / "releases" / "CR-052.md"

_HOST_HOME_RE = re.compile("/" + "home/" + r"[A-Za-z0-9._-]+")
_HOST_USERS_RE = re.compile("/" + "Users/" + r"[A-Za-z0-9._-]+")
_CYRILLIC_RE = re.compile(r"[\u0400-\u04FF]")
_PLACEHOLDER_RE = re.compile(r"\b(?:TO" + r"DO|FI" + r"XME|TB" + r"D)\b")


def _load_executive_rollup() -> Any:
    """Import spanskikh/scripts/executive_rollup.py (fails RED until Hat 3)."""
    scripts_str = str(SCRIPTS_DIR)
    if scripts_str not in sys.path:
        sys.path.insert(0, scripts_str)
    return importlib.import_module("executive_rollup")


def _sample_domain_reports() -> list[dict[str, object]]:
    """Return 3 valid ClusterDomainReport dicts matching schema v1.0.0."""
    return [
        {
            "schema_version": "1.0.0",
            "repo": "sandbox-init",
            "domain": "sdlc_telemetry",
            "generated_at_utc": "2026-12-15T18:00:00Z",
            "status": "OK",
            "metrics": {"total_runs": 4, "failed_runs": 0},
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "telemetry-ops",
            "domain": "telemetry_bitemporal",
            "generated_at_utc": "2026-12-15T18:00:00Z",
            "status": "OK",
            "metrics": {"total_batches": 3, "total_edges": 9},
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "abstract-ops",
            "domain": "pqc_eu_ai_act_posture",
            "generated_at_utc": "2026-12-15T18:00:00Z",
            "status": "OK",
            "metrics": {"pqc_readiness_pct": 100.0},
            "alerts": [],
        },
    ]


@pytest.mark.ac("AC-04")
def test_build_executive_rollup_aggregates_three_healthy_reports() -> None:
    """Verify rollup across all 3 healthy reports yields OK and READY posture."""
    mod = _load_executive_rollup()
    rollup = mod.build_executive_rollup(_sample_domain_reports())

    assert rollup["schema_version"] == "1.0.0"
    assert rollup["overall_status"] == "OK"
    assert rollup["readiness_posture"] == "READY"
    assert rollup["repo_count"] == 3
    assert rollup["missing_repos"] == []
    assert rollup["total_alerts"] == 0
    assert rollup["repo_statuses"] == {
        "sandbox-init": "OK",
        "telemetry-ops": "OK",
        "abstract-ops": "OK",
    }


@pytest.mark.ac("AC-04")
def test_build_executive_rollup_escalates_warn_and_error_posture() -> None:
    """Verify WARN degrades posture and ERROR blocks cluster readiness."""
    mod = _load_executive_rollup()
    warn_reports = _sample_domain_reports()
    warn_reports[1]["status"] = "WARN"
    warn_reports[1]["alerts"] = ["TELEMETRY_EMPTY_DB"]

    warn_rollup = mod.build_executive_rollup(warn_reports)
    assert warn_rollup["overall_status"] == "WARN"
    assert warn_rollup["readiness_posture"] == "DEGRADED"
    assert warn_rollup["total_alerts"] == 1

    err_reports = _sample_domain_reports()
    err_reports[2]["status"] = "ERROR"
    err_reports[2]["alerts"] = ["PQC_CRYPTO_DEBT_BLOCKING", "EU_AI_ACT_UNSAT"]

    err_rollup = mod.build_executive_rollup(err_reports)
    assert err_rollup["overall_status"] == "ERROR"
    assert err_rollup["readiness_posture"] == "BLOCKED"
    assert err_rollup["total_alerts"] == 2


@pytest.mark.ac("AC-04")
def test_build_executive_rollup_flags_missing_expected_repo() -> None:
    """Verify omitting one of the 3 expected repos flags missing_repos & WARN."""
    mod = _load_executive_rollup()
    partial = _sample_domain_reports()[:2]
    rollup = mod.build_executive_rollup(partial)

    assert rollup["missing_repos"] == ["abstract-ops"]
    assert rollup["overall_status"] == "WARN"
    assert rollup["readiness_posture"] == "DEGRADED"
    assert int(rollup["total_alerts"]) >= 1


@pytest.mark.ac("AC-04")
@pytest.mark.parametrize(
    "bad_payload",
    [
        {"repo": "sandbox-init"},
        {
            "schema_version": "9.9.9",
            "repo": "sandbox-init",
            "domain": "sdlc_telemetry",
            "generated_at_utc": "2026-12-15T18:00:00Z",
            "status": "OK",
            "metrics": {},
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "sandbox-init",
            "domain": "sdlc_telemetry",
            "generated_at_utc": "2026-12-15T18:00:00Z",
            "status": "INVALID_STATUS",
            "metrics": {},
            "alerts": [],
        },
        {
            "schema_version": "1.0.0",
            "repo": "sandbox-init",
            "domain": "sdlc_telemetry",
            "generated_at_utc": "2026-12-15T18:00:00Z",
            "status": "OK",
            "metrics": {},
            "alerts": [],
            "unexpected_field": True,
        },
    ],
)
def test_build_executive_rollup_rejects_malformed_reports(
    bad_payload: dict[str, object],
) -> None:
    """Verify malformed report payloads fail closed with ValueError."""
    mod = _load_executive_rollup()
    with pytest.raises(ValueError):
        mod.build_executive_rollup([bad_payload])


@pytest.mark.ac("AC-04")
def test_build_executive_rollup_rejects_duplicate_repo() -> None:
    """Verify duplicate repo entries fail closed with ValueError."""
    mod = _load_executive_rollup()
    reports = _sample_domain_reports()
    with pytest.raises(ValueError):
        mod.build_executive_rollup([reports[0], dict(reports[0])])


@pytest.mark.ac("AC-06")
def test_cr052_spec_rtm_and_hygiene_complete() -> None:
    """Verify CR-052.md embeds Goal, 4-repo scope, Critic audit, and AC-01..06."""
    assert CR052_SPEC.is_file(), "Missing spanskikh/docs/releases/CR-052.md"
    text = CR052_SPEC.read_text(encoding="utf-8")

    assert "FEAT-033" in text
    assert "CLARIFY-GATE: CLEAR (0 escalations)" in text
    for idx in range(1, 7):
        ac_id = f"AC-{idx:02d}"
        assert f"| **{ac_id}** |" in text, f"Missing RTM row for {ac_id}"

    for token in (
        "Goal",
        "Failure Modes",
        "Durability",
        "Explicit Trade-Offs",
        "Domain Grounding",
        "Operability",
        "workflow_rbac",
        "workflow_ui",
        "executive_rollup.py",
    ):
        assert token in text, f"Missing token in CR-052.md: {token}"

    assert _HOST_HOME_RE.search(text) is None
    assert _HOST_USERS_RE.search(text) is None
    assert _CYRILLIC_RE.search(text) is None
    assert _PLACEHOLDER_RE.search(text) is None


@pytest.mark.ac("AC-06")
def test_cr052_manifest_28_tools_unchanged() -> None:
    """Verify cluster_manifest.json retains schema 1.0.0 and 28 product tools."""
    manifest_file = HUB_ROOT / "cluster_manifest.json"
    raw: dict[str, Any] = json.loads(manifest_file.read_text(encoding="utf-8"))
    assert raw["schema_version"] == "1.0.0"
    assert raw["total_disjoint_tools"] == 28
    product_tools = [
        tool
        for entry in raw["repos"].values()
        for tool in entry.get("mcp_tools", [])
    ]
    assert len(product_tools) == len(set(product_tools)) == 28
