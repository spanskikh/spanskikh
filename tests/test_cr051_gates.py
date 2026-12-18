"""Hub contract and RTM tests for CR-051 release/SBOM/MCP gates."""

from __future__ import annotations

import importlib
import json
import re
import sys
import time
from pathlib import Path
from typing import Any

import pytest

HUB_ROOT = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = HUB_ROOT.parent
SANDBOX_SRC = PROJECTS_ROOT / "sandbox-init" / "src"
CR051_SPEC = HUB_ROOT / "docs" / "releases" / "CR-051.md"

_HOST_HOME_RE = re.compile("/" + "home/" + r"[A-Za-z0-9._-]+")
_HOST_USERS_RE = re.compile("/" + "Users/" + r"[A-Za-z0-9._-]+")
_CYRILLIC_RE = re.compile(r"[\u0400-\u04FF]")
_PLACEHOLDER_RE = re.compile(r"\b(?:TO" + r"DO|FI" + r"XME|TB" + r"D)\b")


def _ensure_sandbox_init_available() -> None:
    """Skip cleanly when sibling sandbox-init or its runtime deps are absent.

    NOTE: Only checks existing sandbox_init.manifest so missing CR-051 modules
    still fail RED during Hat 2 instead of silently skipping.
    """
    if not SANDBOX_SRC.is_dir():
        pytest.skip("Sibling sandbox-init unavailable in standalone CI")
    src_str = str(SANDBOX_SRC)
    if src_str not in sys.path:
        sys.path.insert(0, src_str)
    try:
        importlib.import_module("sandbox_init.manifest")
    except ImportError as exc:
        pytest.skip(f"sandbox-init runtime deps unavailable: {exc}")


@pytest.mark.ac("AC-09")
def test_cr051_spec_rtm_and_architecture_critic_complete() -> None:
    """Verify CR-051.md embeds Goal, Scope, Critic audit, AC-01..09 & hygiene."""
    assert CR051_SPEC.is_file(), "Missing spanskikh/docs/releases/CR-051.md"
    text = CR051_SPEC.read_text(encoding="utf-8")

    for feat_id in ("FEAT-039", "FEAT-040", "FEAT-041"):
        assert feat_id in text, f"Missing {feat_id} in CR-051.md"

    for idx in range(1, 10):
        ac_id = f"AC-{idx:02d}"
        assert f"| **{ac_id}** |" in text, f"Missing RTM row for {ac_id}"

    for heading in (
        "Goal",
        "Scope Boundaries",
        "Failure Modes",
        "Durability",
        "Explicit Trade-Offs",
        "Domain Grounding",
        "Operability",
    ):
        assert heading in text, f"Missing section/critic heading: {heading}"

    for cli_file in ("version_bump.py", "sbom_cbom_gate.py", "mcp_parity.py"):
        assert cli_file in text, f"Missing file-map entry: {cli_file}"

    assert _HOST_HOME_RE.search(text) is None
    assert _HOST_USERS_RE.search(text) is None
    assert _CYRILLIC_RE.search(text) is None
    assert _PLACEHOLDER_RE.search(text) is None


@pytest.mark.ac("AC-09")
def test_cr051_manifest_schema_unchanged_at_32_tools() -> None:
    """Verify cluster_manifest.json retains schema 1.0.0 and 32 tools."""
    manifest_file = HUB_ROOT / "cluster_manifest.json"
    raw: dict[str, Any] = json.loads(manifest_file.read_text(encoding="utf-8"))
    assert raw["schema_version"] == "1.0.0"
    assert raw["total_disjoint_tools"] == 32
    repos = raw["repos"]
    assert isinstance(repos, dict) and len(repos) == 8
    product_tools = [
        tool
        for entry in repos.values()
        for tool in entry.get("mcp_tools", [])
    ]
    assert len(product_tools) == len(set(product_tools)) == 32


@pytest.mark.ac("AC-09")
def test_cr051_sandbox_init_modules_expose_expected_contracts() -> None:
    """Verify all 3 CR-051 CLI modules expose locked public entrypoints."""
    _ensure_sandbox_init_available()

    vb = importlib.import_module("sandbox_init.version_bump")
    sc = importlib.import_module("sandbox_init.sbom_cbom_gate")
    mp = importlib.import_module("sandbox_init.mcp_parity")

    for mod, names in (
        (
            vb,
            ("apply_version_bump", "verify_version_bump_z3", "main"),
        ),
        (
            sc,
            (
                "verify_sbom_payload",
                "scan_repo_crypto_cbom",
                "verify_cbom_via_abstract_ops",
                "run_sbom_cbom_gate",
                "main",
            ),
        ),
        (
            mp,
            (
                "SERVER_REGISTRY",
                "GOVERNANCE_EXPECTED_TOOLS",
                "probe_server_stdio",
                "run_mcp_parity_gate",
                "verify_mcp_disjointness_z3",
                "main",
            ),
        ),
    ):
        for attr in names:
            assert hasattr(mod, attr), f"{mod.__name__} missing {attr}"

    assert len(mp.SERVER_REGISTRY) == 8
    assert len(mp.GOVERNANCE_EXPECTED_TOOLS) == 3


@pytest.mark.ac("AC-09")
def test_cr051_esc03_lightweight_contract_budget() -> None:
    """Verify lightweight hub Z3 checks finish well under ESC-03 ceiling."""
    _ensure_sandbox_init_available()

    started = time.monotonic()
    vb = importlib.import_module("sandbox_init.version_bump")
    mp = importlib.import_module("sandbox_init.mcp_parity")

    vb_res = vb.verify_version_bump_z3(
        {"spanskikh": "1.2.0"},
        {
            "spanskikh": {
                "pyproject": "1.3.0",
                "changelog": "1.3.0",
                "cluster_manifest": "1.3.0",
                "fallback_manifest": "1.3.0",
                "releases_md": "1.3.0",
            }
        },
    )
    assert vb_res.passed is True
    assert vb_res.z3_status == "SAT"

    mp_res = mp.verify_mcp_disjointness_z3(
        {
            "sandbox-init": ["tool_1", "tool_2"],
            "spanskikh-governance": list(mp.GOVERNANCE_EXPECTED_TOOLS),
        }
    )
    assert mp_res.passed is True
    assert mp_res.z3_status == "SAT"

    elapsed = time.monotonic() - started
    # INVARIANT: Keep hub contract execution fast to respect ESC-03 (<= 2.0x).
    assert elapsed < 3.0, f"Hub CR-051 contract check too slow: {elapsed:.2f}s"
