# Retrospective: `CR-045` (`logistics-ops` `v2.0.0` Multi-Domain Upgrade & Cluster Sync)

> **Date:** 2026-12-13  
> **Scope:** `logistics-ops` (`v2.0.0`), `sandbox-init` (`v1.0.0`), `spanskikh` (`v1.0.0`)  
> **Linked CAPA:** [`CAPA-020`](../DEFECTS_AND_CAPA.md)

---

## Lessons Learned

- **Bounded Multi-Domain Isolation Preserves Compatibility:** Partitioning `logistics-ops` `v2.0.0` into `core/`, `domains/warehouse/`, `domains/expedition/`, `domains/scm/`, and `analytics/cross_domain.py` preserved backward compatibility across all `7` `v1.0.0` `FastMCP` `stdio` tools (`425` legacy tests stayed green) while adding `3` read-only domain verifiers (`10` tools total, `432` offline tests passed).
- **Why `CR-045` Reverted to Manual Terminal Copy-Paste Instead of `agy` Delegation (`CAPA-020`):**
  1. **Cross-Repository SSoT Fan-Out Without a Single Manifest (`O(N x M)` Literal Drift):** Bumping `logistics-ops` to `v2.0.0` (`+3` tools) required synchronized updates across `18+` files in `3` repositories (`pyproject.toml`, `__init__.py`, `README.md`, `CHANGELOG.md`, `docs/ARCHITECTURE.md`, `tests/test_sbom_and_contracts.py` in `logistics-ops`; `orchestrator.py`, `redteam.py`, `business_uat.py`, `release_audit.py`, and `5` test files in `sandbox-init`; `README.md`, `RELEASES.md`, `CHANGELOG.md`, `docs/PRODUCT_GUIDE.md`, `docs/ARCHITECTURE.md`, `docs/COMPLIANCE_PACK.md`, `docs/DEFECTS_AND_CAPA.md` in `spanskikh`). Duplicated tool counts (`25 -> 28`), red-team counts (`45 -> 50`), UAT counts (`7 -> 8`), and test totals (`755 -> 762`, `839 -> 846`) caused reactive patch cycles whenever one literal was missed.
  2. **Interactive Web-Chat Repair Surface Instead of Headless `agy` Delegation:** Iterative single-assertion failures were repaired via human copy-paste round-trips (`python3 - <<'PY'` heredocs) between web chat and bash rather than delegating one bounded `agy` `Hat 3` task with local file-edit access and a single exit gate (`ruff && mypy --strict && pytest`).
  3. **Upfront Invariant Sweep & Single Manifest Required (`CAPA-020`):** Reserve web chat strictly for `Hat 1 (Architect)` and `Hat 2 (SDET)`, run a single upfront `rg` sweep for stale counts across `sandbox-init/tests/` and `spanskikh/` before cross-repo edits, and consolidate cluster counts/versions into `spanskikh/cluster_manifest.json`.

---

## Rejected Ideas

- **Splitting `logistics-ops` into Three Separate Git Repositories Immediately:** Rejected in favor of bounded internal domain modules (`domains/{warehouse,expedition,scm}/`) sharing `core/` (`MassMg`, `VolMl`, `TempMilliC`, `EpochSec`, `Bps`, GS1 `SSCC-18`/`GTIN-14`, tracked Z3 `QF_LIA` solver) so cross-domain `DuckDB` rollups and the `10`-tool `FastMCP` server run without inter-repo deployment overhead.
- **Continuing Inline `python3 - <<'PY'` String-Replacement Heredocs in Web Chat:** Rejected under `CAPA-020` because blind `str.replace(..., 1)` patches lack live AST/file context and create avoidable indentation and placement retries.

---

## Unlucky Probe-Runs

- **Sibling Version Strip in `logistics-ops/tests/test_sbom_and_contracts.py`:** Replacing `"1.0.0"` with `"2.0.0"` in the allowed-versions set initially broke sibling repo checks (`interview-ops`, `hostel-ops`, `sandbox-init` remain at `"1.0.0"`); resolved by retaining `"1.0.0"` alongside `"2.0.0"`.
- **Incremental `sandbox-init` Test Count Updates (`test_business_uat.py` & `test_sbom_and_contracts.py`):** Updating `25 -> 28` tools, `45 -> 50` red-team cases, and `7 -> 8` UAT scenarios sequentially surfaced separate assertions across `UAT-5`, `test_business_uat.py` (`total_scenarios`, `passed_scenarios`, `count_business_uat_runs`), and `test_sbom_and_contracts.py` (`elif` indentation).
- **System `/tmp` Scratch Path Reminder:** Avoided system `/tmp` in favor of workspace `~/projects/tmp` hygiene discipline.

---

## Release Chat Digest

- **Scope Executed:** Upgraded `spanskikh/logistics-ops` to `v2.0.0` (`core/`, `domains/warehouse/`, `domains/expedition/`, `domains/scm/`, `analytics/cross_domain.py`, `10` disjoint `FastMCP` tools, `432` offline tests passed), synchronized `spanskikh/sandbox-init` (`28`-tool orchestrator, `50/50` red-team across `10` families, `UAT-1..UAT-8`, `release_audit` `0` violations across `7` repos, `compliance_pack` `0` violations), and updated `spanskikh/spanskikh` hub SSoT (`FEAT-019`, `CAPA-020`, `84` hub checks passed) under HITL Git Gate `CAPA-008`.
