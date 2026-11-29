# Changelog

All notable governance, architecture, and cross-cluster release milestones for the `spanskikh/spanskikh` Single Source of Truth (SSoT) portfolio hub are documented in this file.

## [0.10.2] - 2026-11-29 — BUG-010..014 Closure, CAPA-014 Isolated Audit Runner & CAPA-015..016 Cluster Verification
### Objective & Risk Mitigated
- **Closed Residual Risk:** Closed all five Phase B Verification Re-Audit defects (`BUG-010..014`) and both systemic preventive actions (`CAPA-015`, `CAPA-016`) across all 4 product repositories and the SSoT hub (`spanskikh`), institutionalized the OS-Isolated Zero-Context Audit Runner (`sudo -iu auditor` with `chmod 700` home isolation and a separate OAuth principal via `scripts/run_isolated_audit.sh` under `CAPA-014`), eliminated registry numbering gaps (`CAPA-013`, `FEAT-009`, `FEAT-010`), fixed `create-audit-bundle.sh` to retain `.github/workflows/ci.yml` while excluding `.env` and local cache artifacts, closed unclosed Markdown code fences in historical refinement records, synchronized all portfolio docs (`README.md`, `RELEASES.md`, `DEVPROCESS.md`, `GEMINI.md`, `docs/ARCHITECTURE.md`, `docs/PRODUCT_GUIDE.md`, `docs/releases/v1.0.0-refine.md`) to verified `v0.10.2` commits and test counts (`233` product + `3` hub = `236` total), and extended `tests/test_profile_quality.py` to enforce full-tree Markdown integrity, CI parity, and `v0.10.2` defect closure.
- **Traceability:** Defects `BUG-010`, `BUG-011`, `BUG-012`, `BUG-013`, `BUG-014` (`RESOLVED / VERIFIED (v0.10.2)`), Preventive Actions `CAPA-014` (OS-isolated runner), `CAPA-015`, `CAPA-016` (`RESOLVED / VERIFIED (v0.10.2)`), Reserved IDs `CAPA-013`, `FEAT-009`, `FEAT-010`, and `CAPA-011` (`pyproject.toml` `0.10.2` across all 5 repos):
  - `sandbox-init`: commit `2e01a30` (`tag: v0.10.2`) — `83 passed, 3 deselected` (`ruff` `0`, `mypy --strict` `0` in `32` files)
  - `abstract-ops`: commit `247e1b8` (`tag: v0.10.2`) — `54 passed, 1 deselected` (`ruff` `0`, `mypy --strict` `0` in `16` files)
  - `interview-ops`: commit `41e3db0` (`tag: v0.10.2`) — `51 passed, 2 deselected` (`ruff` `0`, `mypy --strict` `0` in `16` files)
  - `hostel-ops`: commit `8c9e96c` (`tag: v0.10.2`) — `45 passed, 2 deselected` (`ruff` `0`, `mypy --strict` `0` in `16` files)
  - **Cluster Offline Product Total:** `233` offline product verification tests (`+36` over `v0.10.1`) + `3` `spanskikh` hub governance checks = `236` total.

### Added & Changed
- `docs/DEFECTS_AND_CAPA.md`: Transitioned `BUG-010`, `BUG-011`, `BUG-012`, `BUG-013`, `BUG-014`, `CAPA-015`, and `CAPA-016` to `RESOLVED / VERIFIED (v0.10.2)` with exact commit SHAs, file paths, and verification counts; documented the OS-Isolated Zero-Context Audit Runner (`sudo -iu auditor`, `chmod 700`, separate OAuth principal, `scripts/run_isolated_audit.sh`) under `CAPA-014`; kept `CAPA-001..016`, `FEAT-001..011`, and `BUG-001..014` contiguous with normalized `###` headings.
- `scripts/run_isolated_audit.sh` & `DEVPROCESS.md`: Added executable `PAGER=cat` OS-isolated audit wrapper generating a fresh bundle via `~/projects/create-audit-bundle.sh`, purging `~auditor/inbox/*` and `~auditor/outbox/*`, staging ONLY the target repo's bundle and prompt read-only (`0400`) in `~auditor/inbox/`, and printing/executing the read-only `sudo -iu auditor` audit command saving reports to `<repo>/audits/`; codified the OS-isolated runner under `CAPA-014` in `DEVPROCESS.md`.
- `~/projects/create-audit-bundle.sh`: Replaced `-path './.git*'` with `-path './.git'` (preserving `.github/workflows/ci.yml` in audit bundles) and excluded `.env`, `.env.*`, `.mypy_cache`, `.pytest_cache`, `.ruff_cache`, `.hypothesis`, and all nested `__pycache__` directories.
- `docs/PRODUCT_GUIDE.md`: Synced Section 3 & Section 4 to verified `v0.10.2` guardrails (`BUG-010..014`, iterative Z3 `unsat_core()`, cross-bed `expected_bed_id` binding, hyphenated-skill guard, unique `rule_id` validation, clean-clone audit checks) and exact `83/54/51/45` offline counts, qualified mock-transport CI harnesses vs. live `Ollama` / `pgvector` runs, and added standalone `FEAT-011` quickstarts in Section 5.
- `README.md`, `docs/ARCHITECTURE.md`, `GEMINI.md`, `docs/releases/v1.0.0-refine.md`, `RELEASES.md`, & `pyproject.toml`: Synced the 4-repository portfolio matrix, architecture diagrams, and `v1.0.0` bootstrap baseline to `v0.10.2` commits (`2e01a30`, `247e1b8`, `41e3db0`, `8c9e96c`) and exact offline test counts (`83`, `54`, `51`, `45`; `233` product / `236` portfolio), and synchronized `spanskikh/pyproject.toml` to `0.10.2`.
- `docs/releases/v0.8.0-refine.md`, `docs/releases/v0.9.0-refine.md`, `scripts/run_logged.sh`, & `tests/test_profile_quality.py`: Closed unclosed ```` ```text ```` fences, exported `PAGER=cat GIT_PAGER=cat GH_PAGER=cat` in `scripts/run_logged.sh`, and extended `tests/test_profile_quality.py` to enforce `.github/workflows/ci.yml == docs/ci/ci.yml`, `scripts/run_isolated_audit.sh` hygiene, `RESOLVED / VERIFIED (v0.10.2)` closure (`0` `OPEN (Target: v0.10.2)` remaining), contiguous `BUG`/`CAPA`/`FEAT` IDs, balanced fences, and valid relative links across all tracked non-audit `*.md` files.

### Verification Evidence
- `./scripts/run_logged.sh v0102_close_ruff -- ../sandbox-init/.venv/bin/ruff check tests`: `All checks passed!` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh v0102_close_mypy -- ../sandbox-init/.venv/bin/mypy --strict tests`: `Success: no issues found in 1 source file` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh v0102_close_pytest -- ../sandbox-init/.venv/bin/pytest -v -m "not integration"`: `3 passed` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh v0102_close_release_audit -- env PYTHONPATH=../sandbox-init/src ../sandbox-init/.venv/bin/python -m sandbox_init.release_audit --all-repos --projects-root .. --target-version 0.10.2 --format summary`: `passed=True`, `repos=spanskikh,sandbox-init,abstract-ops,interview-ops,hostel-ops`, `target_version=0.10.2`, `violations=0` (`EXIT_CODE: 0`).

## [0.10.1] - 2026-11-29 — BUG-006..009, CAPA-014 & FEAT-011: Two-Phase Black-Box Audit Remediation & Portfolio Hardening
### Objective & Risk Mitigated
- **Closed Residual Risk:** Closed all four product-level defects uncovered during the `2026-11-28` Phase A zero-context Black-Box Audit (`BUG-006` authoritative PostgreSQL `clean_state` bypass, `BUG-007` unverified job-description skill sneak-in & missing date-order validation, `BUG-008` incomplete Z3 priority-ordered policy semantics, and `BUG-009` unsynchronized file-backed `DuckDB` concurrency & missing parent directory creation), institutionalized the **Two-Phase Black-Box Audit Gate** and full-tree `*.py` English-only / duplicate-header hygiene gates (`CAPA-014`), and shipped standalone zero-knowledge `python:3.12-slim` Docker + offline CLI demos across all 4 product repositories (`FEAT-011`).
- **Traceability:** Defects `BUG-006`, `BUG-007`, `BUG-008`, `BUG-009`, Preventive Action `CAPA-014`, Package Version Sync `CAPA-011`, and Feature `FEAT-011` across:
  - `hostel-ops`: commit `dc4e07f` (`tag: v0.10.1`) — `31 passed, 2 deselected` (`ruff` `0`, `mypy --strict` `0`)
  - `interview-ops`: commit `7a7868b` (`tag: v0.10.1`) — `44 passed, 2 deselected` (`ruff` `0`, `mypy --strict` `0`)
  - `abstract-ops`: commit `311594e` (`tag: v0.10.1`) — `47 passed, 1 deselected` (`ruff` `0`, `mypy --strict` `0`)
  - `sandbox-init`: commit `aa2bf73` (`tag: v0.10.1`) — `75 passed, 3 deselected` (`ruff` `0`, `mypy --strict` `0`)
  - **Cluster Offline Product Total:** `197` passing offline tests (`+31` new regression, concurrency, property, and hygiene tests over `v0.10.0`).

### Added & Changed
- `docs/DEFECTS_AND_CAPA.md`: Marked `BUG-006`, `BUG-007`, `BUG-008`, `BUG-009`, `CAPA-014`, and `FEAT-011` as `RESOLVED / VERIFIED (v0.10.1)` with exact commit SHAs, `v0.10.1` tags, and verification metrics; closed `FEAT-001..005` (`v0.10.0`) and registered `FEAT-006..008` (`v1.0.0-refine.md`) in the canonical Feature Backlog.
- `RELEASES.md` & `CHANGELOG.md`: Recorded the `v0.10.1` hardening & audit remediation release matrix and cross-repo metrics.
- `README.md` & `docs/ARCHITECTURE.md`: Sharpened the portfolio entrypoint for LinkedIn hiring managers and principal architects unifying Senior AI QA / SDET and AI Systems / Test Architect positioning around deterministic neuro-symbolic verification (`Z3`, `Pydantic v2`, `PostgreSQL GiST`, `DuckDB`, `CEGIS`, `Hypothesis`, `CycloneDX SBOM`) and `CAPA-014` two-phase black-box governance, with a `v0.10.1` 4-repo matrix and standalone quickstarts (`FEAT-011`).
- `DEVPROCESS.md`, `scripts/run_logged.sh`, `tests/test_profile_quality.py`, & `pyproject.toml`: Codified the Two-Phase Black-Box Audit Gate (`CAPA-014`), added `./scripts/run_logged.sh`, extended profile quality tests to enforce full-tree `*.md`/`*.py` hygiene and unique `CHANGELOG.md` release headers, and synchronized `[project].version = "0.10.1"` (`CAPA-011`).
- `audits/`: Generated fresh Phase B (Verification Re-Audit) bundles and zero-context prompts for `hostel-ops`, `interview-ops`, `abstract-ops`, and `sandbox-init`, plus a dedicated Portfolio-Wide Black-Box Audit bundle and prompt for `spanskikh/spanskikh`.

### Verification Evidence
- `./scripts/run_logged.sh v0101_ruff -- ../sandbox-init/.venv/bin/ruff check tests`: `All checks passed!` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh v0101_mypy -- ../sandbox-init/.venv/bin/mypy --strict tests`: `Success: no issues found in 1 source file` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh v0101_pytest -- ../sandbox-init/.venv/bin/pytest -v -m "not integration"`: `3 passed` (full-tree `*.md`/`*.py` hygiene, `CAPA-014`/`v0.10.1` governance invariants, unique `CHANGELOG.md` headers, and local/cross-repo link integrity, `EXIT_CODE: 0`).
- `sandbox_init.release_audit --repo-root ~/projects/spanskikh --target-version 0.10.1 --format summary`: `passed=True`, `violations=0` (`0` version/governance/path/Cyrillic violations across `spanskikh` and `0` code/doc/version/governance violations across all 5 repos outside historical Phase A `audits/*-20261128-*.md` snapshots).

## [0.10.0] - 2026-11-23 — CR-028..CR-031: Pre-Release Audit CLI, W3C Trace Correlation, Red-Teaming & Business UAT
### Objective & Risk Mitigated
- **Closed Residual Risk:** Delivered autonomous pre-release auditing (`FEAT-001`), deterministic `Ollama` warmup preflight (`FEAT-002`), cross-agent W3C / `OpenInference` `trace_id` propagation & Golden Trace replay (`FEAT-003`, `FEAT-005`), a 25-attack `PyRIT`-style adversarial red-teaming gate (`FEAT-004`, `0` false `SAT` escapes), and an automated 5-scenario Business UAT suite (`UAT-1..UAT-5`) validating `docs/PRODUCT_GUIDE.md` (`169/169` offline cluster tests green).
- **Traceability:** Change Requests `CR-028`, `CR-029`, `CR-030`, `CR-031`, `docs/releases/v0.10.0-retrospective.md`, and `docs/releases/v1.0.0-refine.md`.

## [0.9.1] - 2026-11-23 — BUG-005 & CAPA-010..012: Hosted CI Fallback, Version Sync & Unified Feature Backlog
### Objective & Risk Mitigated
- **Closed Residual Risk:** Resolved hosted GitHub Actions Python interpreter path failure (`BUG-005`, `CAPA-010`), mandated `[project].version` synchronization with Git tags (`CAPA-011`), and established the unified `FEAT-XXX` Feature Backlog in `docs/DEFECTS_AND_CAPA.md` (`CAPA-012`).

## [0.9.0] - 2026-11-23 — CR-024..CR-027: Workspace Agent Anchor, FastMCP Supervisor & Shared SBOM Sanitizer
### Objective & Risk Mitigated
- **Closed Residual Risk:** Tracked `GEMINI.md` workspace anchor, codified two-phase `agy` plan-then-edit + HITL Git gate (`CAPA-008`, `CAPA-009`), published `docs/PRODUCT_GUIDE.md`, and unified all 4 dev repos behind the 4-hop `FastMCP` `stdio` Supervisor/Worker pipeline (`CR-025`) and shared `CycloneDX` PEP 610 sanitizer (`CR-026`).

## [0.8.0] - 2026-11-23 — CR-022 & CR-023: Cross-Cluster Z3 Resource Contract, SBOM Gate & Rubric Sign-Off
### Objective & Risk Mitigated
- **Closed Residual Risk:** Enforced cross-cluster `hippo`/`rhino` Z3 RAM budgets, 12-tool FastMCP namespace disjointness, PEP 610 `file://` SBOM sanitization (`BUG-004` / `CAPA-007`), and grammar-constrained `Ollama` LLM-as-a-Judge evaluation (`BUG-003` / `CAPA-006`, `139/139` offline + live tests green).

## [0.7.0] - 2026-11-23 — CR-017..CR-021: Root Portfolio Hub & SSoT Consolidation
### Objective & Risk Mitigated
- **Closed Residual Risk:** Launched `spanskikh/spanskikh` as the public root GitHub profile hub (`CR-018`), consolidated cluster governance SSoT documents (`CAPA-004`), and closed full-tree Markdown Cyrillic hygiene blind spots (`BUG-002` / `CAPA-005`).
