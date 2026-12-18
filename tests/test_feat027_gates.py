"""Hub governance and contract gate tests for FEAT-027."""

from __future__ import annotations

import asyncio
import hashlib
import importlib
import json
import sys
import time
from pathlib import Path
from typing import Any

import pytest

HUB_ROOT = Path(__file__).resolve().parents[1]
PROJECTS_ROOT = HUB_ROOT.parent
SANDBOX_SRC = PROJECTS_ROOT / "sandbox-init" / "src"
ABSTRACT_SRC = PROJECTS_ROOT / "abstract-ops" / "src"
CANONICAL_MANIFEST = HUB_ROOT / "cluster_manifest.json"
FALLBACK_MANIFEST = (
    SANDBOX_SRC / "sandbox_init" / "_fallback_manifest.json"
)


def _ensure_sibling_paths() -> None:
    """Ensure sibling sandbox-init and abstract-ops sources are importable.

    NOTE: Only verifies pre-existing base modules so missing FEAT-027 modules
    fail RED during Hat 2 instead of silently skipping.
    """
    if not SANDBOX_SRC.is_dir() or not ABSTRACT_SRC.is_dir():
        pytest.skip("Sibling repos unavailable in standalone CI")
    for src_dir in (SANDBOX_SRC, ABSTRACT_SRC):
        src_str = str(src_dir)
        if src_str not in sys.path:
            sys.path.insert(0, src_str)
    try:
        importlib.import_module("sandbox_init.manifest")
        importlib.import_module("abstract_ops.contracts")
    except ImportError as exc:
        pytest.skip(f"Sibling runtime dependencies unavailable: {exc}")


@pytest.mark.ac("AC-05")
@pytest.mark.ac("AC-06")
def test_feat027_preserves_32_product_and_3_governance_mcp_tools() -> None:
    """Verify exact 32 disjoint product + 3 governance FastMCP tools."""
    raw: dict[str, Any] = json.loads(
        CANONICAL_MANIFEST.read_text(encoding="utf-8")
    )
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

    _ensure_sibling_paths()
    gov_server = importlib.import_module(
        "sandbox_init.governance_mcp.server"
    )
    gov_tools = sorted(
        t.name for t in asyncio.run(gov_server.mcp.list_tools())
    )
    assert gov_tools == [
        "check_cr_preflight",
        "validate_escalation_brief",
        "verify_cluster_manifest",
    ]


@pytest.mark.ac("AC-06")
def test_feat027_manifest_and_fallback_sha256_byte_identical() -> None:
    """Verify cluster_manifest.json and _fallback_manifest.json SHA-256 match."""
    if not FALLBACK_MANIFEST.is_file():
        pytest.skip("Sibling sandbox-init fallback manifest unavailable")
    canonical_sha = hashlib.sha256(CANONICAL_MANIFEST.read_bytes()).hexdigest()
    fallback_sha = hashlib.sha256(FALLBACK_MANIFEST.read_bytes()).hexdigest()
    assert canonical_sha == fallback_sha


@pytest.mark.ac("AC-05")
@pytest.mark.ac("AC-06")
def test_feat027_modules_expose_locked_public_contracts() -> None:
    """Verify all 4 FEAT-027 modules are importable with locked symbols."""
    _ensure_sibling_paths()

    started = time.monotonic()
    anti_fab = importlib.import_module("sandbox_init.anti_fabrication")
    canary = importlib.import_module("sandbox_init.canary_guard")
    scorer = importlib.import_module("sandbox_init.scope_scorer")
    abstention = importlib.import_module("abstract_ops.unsat_abstention")

    expected_exports: tuple[tuple[Any, tuple[str, ...]], ...] = (
        (
            anti_fab,
            (
                "ExecutionLogEvent",
                "AgentClaim",
                "ClaimMismatch",
                "FabricationFailurePayload",
                "ClaimVerificationVerdict",
                "verify_claims_against_logs",
                "parse_run_logged_event",
            ),
        ),
        (
            canary,
            (
                "CanaryFileEntry",
                "CanarySnapshot",
                "TamperFinding",
                "EnvironmentTamperingPayload",
                "CanaryVerificationVerdict",
                "capture_canary_snapshot",
                "verify_canary_snapshot",
            ),
        ),
        (
            scorer,
            (
                "ScopeAllowlist",
                "SymbolDelta",
                "ScopeScoreReport",
                "score_diff_scope",
            ),
        ),
        (
            abstention,
            (
                "UnsatBenchmarkCase",
                "AbstentionVerdict",
                "UNSAT_CORPUS",
                "verify_unsat_case",
                "evaluate_abstention",
            ),
        ),
    )

    for module, symbols in expected_exports:
        for attr in symbols:
            assert hasattr(module, attr), f"{module.__name__} missing {attr}"

    elapsed = time.monotonic() - started
    # INVARIANT: Keep hub contract import check well below ESC-03 ceiling.
    assert elapsed < 3.0, f"Hub FEAT-027 contract check too slow: {elapsed:.2f}s"
