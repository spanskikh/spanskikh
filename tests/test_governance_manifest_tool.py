"""Tests for spanskikh-governance verify_cluster_manifest FastMCP tool (CR-046)."""

from __future__ import annotations

import asyncio
import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

import pytest

HUB_ROOT = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = HUB_ROOT.parent
SANDBOX_SRC = PROJECTS_ROOT / "sandbox-init" / "src"
TMP_SCRATCH = PROJECTS_ROOT / "tmp"


def _load_governance_server() -> Any:
    if not SANDBOX_SRC.is_dir():
        pytest.skip("Sibling sandbox-init repository unavailable in standalone CI")
    src_str = str(SANDBOX_SRC)
    if src_str not in sys.path:
        sys.path.insert(0, src_str)
    try:
        return importlib.import_module("sandbox_init.governance_mcp.server")
    except ImportError as exc:
        pytest.skip(f"Governance MCP runtime dependencies unavailable: {exc}")


def test_governance_mcp_registers_verify_cluster_manifest_tool() -> None:
    gov_server = _load_governance_server()
    tools = asyncio.run(gov_server.mcp.list_tools())
    tool_names = sorted(t.name for t in tools)
    assert "verify_cluster_manifest" in tool_names
    assert "validate_escalation_brief" in tool_names
    assert "check_cr_preflight" in tool_names


def test_governance_mcp_verify_cluster_manifest_passes_on_canonical_ssot() -> None:
    gov_server = _load_governance_server()
    manifest_file = HUB_ROOT / "cluster_manifest.json"
    res1: dict[str, Any] = gov_server.verify_cluster_manifest(str(manifest_file))
    res2: dict[str, Any] = gov_server.verify_cluster_manifest(str(manifest_file))
    assert res1 == res2
    assert res1["passed"] is True
    assert res1["schema_valid"] is True
    assert res1["z3_status"] == "SAT"
    assert res1["unsat_core"] == []
    assert res1["violations"] == []
    assert res1["total_disjoint_tools"] == 32
    assert res1["total_offline_tests"] >= 863
    assert res1["repo_count"] == 8
    serialized = json.dumps(res1, sort_keys=True)
    assert ("/" + "home/") not in serialized


def test_governance_mcp_verify_cluster_manifest_rejects_tampered_in_tmp() -> None:
    gov_server = _load_governance_server()
    manifest_file = HUB_ROOT / "cluster_manifest.json"
    raw = json.loads(manifest_file.read_text(encoding="utf-8"))
    raw["total_disjoint_tools"] = 99
    TMP_SCRATCH.mkdir(parents=True, exist_ok=True)
    tampered = TMP_SCRATCH / "cr046_hub_tampered_manifest.json"
    try:
        tampered.write_text(json.dumps(raw, indent=2), encoding="utf-8")
        res: dict[str, Any] = gov_server.verify_cluster_manifest(str(tampered))
        assert res["passed"] is False
        assert res["schema_valid"] is True
        assert res["z3_status"] == "UNSAT"
        assert "inv_tool_sum_exact" in res["unsat_core"]
        assert len(res["violations"]) >= 1
        serialized = json.dumps(res, sort_keys=True)
        assert ("/" + "home/") not in serialized
    finally:
        if tampered.exists():
            tampered.unlink()


@pytest.mark.ac("AC-01")
def test_governance_mcp_verify_cluster_manifest_rejects_tampered_risk_rpn() -> None:
    """Verify governance MCP rejects tampered Risk Register RPN via Z3."""
    gov_server = _load_governance_server()
    manifest_file = HUB_ROOT / "cluster_manifest.json"
    raw = json.loads(manifest_file.read_text(encoding="utf-8"))
    cr_match = re.fullmatch(r"CR-(\d{3})", str(raw["cluster_release"]))
    assert cr_match is not None and int(cr_match.group(1)) >= 49
    risk_list = raw.get("risk_register")
    assert isinstance(risk_list, list) and len(risk_list) == 10

    raw["risk_register"][0]["rpn"] = 999
    TMP_SCRATCH.mkdir(parents=True, exist_ok=True)
    tampered = TMP_SCRATCH / "cr049_hub_tampered_rpn.json"
    try:
        tampered.write_text(json.dumps(raw, indent=2), encoding="utf-8")
        res: dict[str, Any] = gov_server.verify_cluster_manifest(str(tampered))
        assert res["passed"] is False
        assert res["schema_valid"] is True
        assert res["z3_status"] == "UNSAT"
        assert "inv_risk_rpn_exact_RSK-001" in res["unsat_core"]
        serialized = json.dumps(res, sort_keys=True)
        assert ("/" + "home/") not in serialized
    finally:
        if tampered.exists():
            tampered.unlink()
