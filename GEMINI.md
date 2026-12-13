# Workspace Agent Instructions (`~/projects/GEMINI.md`)

Workspace-wide instruction anchor for the `spanskikh` 7-repository neuro-symbolic verification cluster (`spanskikh`, `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops` at the frozen **`v1.0.0`** baseline plus 6th public product `telemetry-ops` at **`v0.1.0`**; `723` offline product tests [`688` `v1.0.0` cohort + `35` `telemetry-ops` `v0.1.0`] + `84` hub governance/script/mutation checks = `807` total, plus `8/8` live `@pytest.mark.integration` tests passed on `v0.10.2` and `1/1` live `Mosquitto 2.0`/gRPC integration test in `telemetry-ops` `v0.1.0` CI `49130037953`).

## 1. Single Source of Truth (SSoT)
- **Canonical Process Standard:** Read and follow `~/projects/spanskikh/DEVPROCESS.md` (Frozen `v1.0.0` Agentic SDLC Baseline, `FEAT-006`, `FEAT-012`, `FEAT-013`, `CAPA-019`) as the authoritative SSoT before editing any repository.
- **Canonical Governance Registry:**
  - Release roadmap & CR traceability: `~/projects/spanskikh/RELEASES.md`
  - Defect log (`BUG-001..015`), preventive rules (`CAPA-001..019`) & feature backlog (`FEAT-001..016`): `~/projects/spanskikh/docs/DEFECTS_AND_CAPA.md`
  - Regulatory AI compliance dossier (EU AI Act Art. 9/12/14/15 & ISO/IEC 42001): `~/projects/spanskikh/docs/COMPLIANCE_PACK.md`
  - Business product & operator workflows: `~/projects/spanskikh/docs/PRODUCT_GUIDE.md`
  - Retrospectives & refinement backlogs (`FEAT-XXX -> CR-XXX`): `~/projects/spanskikh/docs/releases/`
- **Anti-Duplication (`CAPA-004` / `CAPA-005`):** Never duplicate `DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, or `docs/releases/*` inside the 6 dev repos (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `telemetry-ops`).
- **Rule Discovery Compatibility (`CAPA-008`):** `~/projects/GEMINI.md` and `~/projects/AGENTS.md` symlink to `spanskikh/GEMINI.md`. Antigravity CLI (`agy`) auto-loads both `GEMINI.md` and `AGENTS.md` and deduplicates by resolved path; note that directory walk-up stops at a child repository's `.git` boundary, so launch workspace-wide sessions from `~/projects` (`--add-dir ~/projects`) or explicitly read `~/projects/spanskikh/DEVPROCESS.md`.

## 2. Agent Roles, Two-Phase Protocol & Traceability
- **Primary Coding & Verification Agent:** Antigravity CLI (`agy` v1.5.13, FastMCP-native). User-level allow/deny command permissions are enforced in `~/.config/antigravity/settings.json`.
- **Workspace Root Launch (`--add-dir ~/projects`, `CAPA-008`):** Launch `agy` from `~/projects` (or pass `--add-dir ~/projects`) to load `~/projects/GEMINI.md`, access `spanskikh/` SSoT files, and edit target dev repos without workspace-boundary truncation.
- **Two-Phase Plan-Then-Edit Gate (`CAPA-008`):**
  - **Phase 1 (`--mode plan`):** Fast read-only pass inspecting `DEVPROCESS.md`, `docs/releases/vX.Y.Z-refine.md`, and target contracts (`models.py`, `contracts.py`, `server.py`, tests per `CAPA-002`) routed to `logs/vX.Y.Z-crNNN-plan.log`.
  - **Phase 2 (`--mode accept-edits`):** Execute approved edits, persist `docs/dev-log/` artifact, run `./scripts/run_logged.sh` verification gates (`ruff`, `mypy --strict`, `pytest`), update `CHANGELOG.md`, and route output to `logs/vX.Y.Z-crNNN-edit.log`.
- **Prompt & Phase-Log Auditability (`CAPA-009`):** Archive exact Phase 1 and Phase 2 prompt summaries, CLI flags, commit SHAs, and `logs/vX.Y.Z-crNNN-{plan,edit}.log` paths for every CR in `docs/releases/vX.Y.Z-retrospective.md`.
- **Mandatory Defect/CAPA Sync, CI Python Fallback, Version Sync & Backlog Intake (`CAPA-010..012`):** Register every `BUG-XXX`, `CAPA-XXX`, and feature request (`FEAT-001..016`) in `~/projects/spanskikh/docs/DEFECTS_AND_CAPA.md` (pulling `FEAT-XXX` into `docs/releases/vX.Y.Z-refine.md` to form `CR-XXX` items per `CAPA-012`), use `PYTHON_BIN -> .venv/bin/python -> python3 -> python` fallback in shell wrappers (`CAPA-010`), and synchronize `[project].version = "X.Y.Z"` in `<repo>/pyproject.toml` whenever a repo changes in release/patch `vX.Y.Z` (`CAPA-011`).
- **Two-Phase Black-Box Audit, OS-Isolated Runner, Clean-Slate Packaging & Honest Doc Sync (`CAPA-014..016`):** Before tagging major/hardening releases (`v0.10.x`, `v1.0.0`), run Phase A Discovery -> Patch -> Phase B Verification Re-Audit + Portfolio Hub Audit via `spanskikh/scripts/create-audit-bundle.sh` and the OS-isolated `sudo -u auditor -H` runner (`spanskikh/scripts/run_isolated_audit.sh`, `stat`-verified `chmod 700` on developer `$HOME` and `~auditor` + separate OAuth principal, `agy --mode plan`, `CAPA-014`), enforce PEP 517 `[build-system]`, active `.github/workflows/ci.yml`, non-root Docker named volumes/healthchecks, and clean bundle exclusions (`CAPA-015`), and keep `ENGINEERING_PROFILE.md`, `PRODUCT_GUIDE.md`, honest mock-vs-live framing, and generic `/(?:home|Users)/[A-Za-z0-9._-]+/` hygiene regexes synchronized (`CAPA-016`).
- **Aider:** Deferred; do not introduce Aider workflows or dependencies.
- **Local `Ollama`:** Restricted strictly to domain/business features and grammar-constrained LLM-as-a-Judge tests (`CAPA-006`: pass `<PydanticModel>.model_json_schema()`, `temperature=0.0`, `timeout >= 180.0s`). Do not use paid cloud APIs in domain code or tests.

## 3. Human-in-the-Loop (HITL) Git Gate (`CAPA-008`)
- **Agent-Allowed Actions:** Edit files, run non-mutating git inspection (`git status`, `git diff`, `git log`, `git rev-parse`), and execute verification gates (`ruff`, `mypy --strict`, `pytest`).
- **Human-Only Actions (STRICTLY FORBIDDEN FOR AGENTS):** Never run `git commit`, `git tag`, `git push`, or `rm -rf` (also blocked in `~/.config/antigravity/settings.json`).
- **Handoff Requirement:** After completing edits and verification, present `git status` and a concise diff summary (`git diff --stat`) so the human reviews `git diff`, executes `git commit` / `git tag` / `git push`, and signs off the release.

## 4. FastMCP `stdio` Conventions (`agy mcp`)
- **Server Management:** Manage MCP registrations with `agy mcp list`, `agy mcp add`, `agy mcp enable`, `agy mcp disable`, and `agy mcp remove` (global config at `~/.gemini/config/mcp_config.json`).
- **CLI Syntax (`stdio` default):** Flags must precede `<name>`; e.g. `agy mcp add <name> <repo>/.venv/bin/python3 -m <pkg>.server`.
- **`stdio` Transport Hygiene:** FastMCP servers using `stdio` must never write logs or banners to `stdout`; route diagnostics strictly to `stderr` or `logs/`.
- **Zero-Guesswork Contract Rule (`CAPA-002`):** Always inspect `models.py` and `server.py` (or `mcp_server.py`) before writing MCP clients or tests. Preserve `23`-tool `FastMCP` namespace disjointness across the `6` dev repos (`19` `v1.0.0` baseline tools + `4` `telemetry_*` tools in `telemetry-ops`: `telemetry_get_cell_topology`, `telemetry_verify_cell_state`, `telemetry_query_bitemporal_state`, `telemetry_run_chaos_simulation`).

## 5. Toolchain, Code Style & Verification Gates
- **Local `.venv/bin/` First:** Run `.venv/bin/ruff`, `.venv/bin/mypy --strict`, and `.venv/bin/pytest` inside each repository.
- **`ruff` E501 String Literal Cap:** Keep Python string literals `<= 85` characters (`ruff format` does not wrap long string literals, causing `E501 > 100`).
- **Strict Typing:** `mypy --strict` must pass with `0` errors across `src` and `tests`.
- **Log Routing (`CAPA-003`):** Route all `ruff`, `mypy`, and `pytest` outputs to `logs/` (via `./scripts/run_logged.sh <task> -- <cmd>`, PID-scoped `YYYYMMDD-HHMMSS-<pid>_<task>.log`, printing at most `15` tail lines per stream to stdout/stderr). Never write temporary files to system `/tmp` (use `~/projects/tmp/` for scratchpad helpers).
- **Non-Interactive Shell Hygiene:** Always set `PAGER=cat GIT_PAGER=cat GH_PAGER=cat` in automated commands; never paste `set -e` into multi-line interactive shells.

## 6. Hygiene, Language & SBOM Rules
- **English-Only Git Artifacts (`CAPA-002` / `CAPA-005` / `CAPA-014`):** All Git-tracked code (`*.py`), comments, docstrings, and Markdown files (`*.md`) must be strictly in English with zero Cyrillic characters, zero duplicate `CHANGELOG.md` release headers, and zero unfinished placeholder markers (forbidden by automated doc audits).
- **Zero Hardcoded Home Paths (`CAPA-016`):** Never write hardcoded `/home/<user>/` or `/Users/<user>/` paths or secrets (`ghp_...`, `sk-...`) in tracked files or generated artifacts; always use `~/` or relative paths and generic `/(?:home|Users)/[A-Za-z0-9._-]+/` regex patterns in hygiene tests.
- **SBOM PEP 610 Sanitization (`CAPA-007`):** Strip local `file://` `externalReferences` from `CycloneDX` SBOM outputs before asserting path hygiene or publishing artifacts.
- **Stateful DDL Safety (`CAPA-001`):** Never rely on `CREATE TABLE IF NOT EXISTS` to evolve constraints or indexes on existing PostgreSQL/DuckDB tables; use idempotent catalog checks (`pg_constraint`, `pg_indexes`) and verify against live `rhino` integration tests.
