# Cluster Defect Log & Process Improvements (CAPA Registry)

This register tracks real defects discovered during verification across the `hippo` + `rhino` neuro-symbolic cluster (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`), their root causes, regression tests, and systemic Corrective & Preventive Actions (`CAPA`).

## Summary Matrix

| Defect ID | Repo / CR | Severity | Status | Summary | Root Cause | Process Improvement |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BUG-009** | `sandbox-init` (`aa2bf73`), `abstract-ops` (`311594e`) (`v0.10.1`) | Medium (DuckDB Concurrency & Path Init) | **RESOLVED / VERIFIED (`v0.10.1`)** | Opening per-request `duckdb.connect()` file handles without locking or `mkdir(parents=True)` causes `duckdb.IOException` under concurrent MCP calls or missing directories. | Unsynchronized per-call `duckdb.connect()` without directory bootstrap or thread lock. | **CAPA-014** |
| **BUG-008** | `abstract-ops` (`311594e`, `v0.10.1`) | High (Unsound Z3 Priority Semantics) | **RESOLVED / VERIFIED (`v0.10.1`)** | Pairwise `ALLOW`/`DENY` conflict check ran only when `r1.priority == r2.priority`, and shadowing ignored intermediate opposite-effect rules. | Z3 verifier modeled rules independently rather than priority-ordered effective activation. | **CAPA-014** |
| **BUG-007** | `interview-ops` (`7a7868b`, `v0.10.1`) | High (Anti-Hallucination Bypass) | **RESOLVED / VERIFIED (`v0.10.1`)** | `global_vocab` only indexed candidate SSOT skills and LLM-reported `missing_required_skills`, allowing unverified `job_description` skills sneaked into `bullet_text` to pass as `SAT`; `start_year <= end_year` was unvalidated. | Lexical guard omitted `job_description` tokens and canonical skill lexicon; Pydantic lacked date-order validator. | **CAPA-014** |
| **BUG-006** | `hostel-ops` (`dc4e07f`, `v0.10.1`) | High (DB State Bypass / TOCTOU) | **RESOLVED / VERIFIED (`v0.10.1`)** | `audit_hostel_checkin` and `ingest_operator_checkin_note` discarded live PostgreSQL `clean_state`, trusting caller-supplied `event.room_status`, and `commit_verified_checkin` updated `clean_state` without `WHERE clean_state = 'CLEAN'`. | Authoritative DB bed state was unpacked as `_` instead of passed into Z3 and guarded in SQL `UPDATE`. | **CAPA-014** |
| **BUG-005** | `sandbox-init` (`CR-024` / `v0.9.1`) | Medium (CI Portability & Registry Drift) | **RESOLVED / VERIFIED (`v0.9.1`)** | GitHub Actions run `45188880471` failed in `test_run_integration_script_dry_run` because `scripts/run_integration.sh` hardcoded `.venv/bin/python` absent on hosted CI runners, and `BUG-005` was initially patched in `CHANGELOG.md` without updating `DEFECTS_AND_CAPA.md` or `pyproject.toml`. | Shell wrapper assumed local `.venv/bin/python` instead of `PYTHON_BIN -> .venv/bin/python -> python3 -> python` fallback; release closeout lacked mandatory `DEFECTS_AND_CAPA.md` and `pyproject.toml` sync gates. | **CAPA-010**, **CAPA-011** |
| **BUG-004** | All 4 dev repos (`v0.8.0` / `CR-026`) | High (Supply-Chain Hygiene) | **RESOLVED / VERIFIED (`v0.8.0` / `v0.9.0`)** | Editable CI installs wrote PEP 610 `file:///home/<user>/...` URIs into `CycloneDX` SBOM `externalReferences`, tripping host-path hygiene assertions. | `pip install -e ".[dev]"` embeds local `direct_url.json` metadata serialized by `cyclonedx-py environment`. | **CAPA-007** |
| **BUG-003** | All 4 dev repos (`CR-023`) | Medium (Oracle Determinism & Timeout) | **RESOLVED / VERIFIED (`v0.8.0`)** | Live `Ollama` doc rubric judge hit `httpx.ReadTimeout` (`60.0s`) on cold CPU load and drifted from `DocRubricScore` schema under generic `"format": "json"`. | Generic JSON mode does not enforce JSON Schema fields/lengths, and `60.0s` timeout was below cold CPU GGUF load + prefill latency. | **CAPA-006** |
| **BUG-002** | All 4 dev repos (`CR-021`) | Medium (Test Blind Spot) | **RESOLVED / VERIFIED (`v0.7.0`)** | Cyrillic character `(Cyrillic 'ty')` in `docs/releases/v0.7.0-refine.md` bypassed `tests/test_docs_quality.py`. | `audit_documentation` scanned only `required_files` rather than all tracked `*.md` files. | **CAPA-005** |
| **BUG-001** | `hostel-ops` (`CR-007`) | High (Data Integrity / TOCTOU) | **RESOLVED / VERIFIED (`v0.3.0`)** | Overlapping bookings (`[10, 14)` vs `[12, 16)`) both committed on live `rhino` PostgreSQL under barrier concurrency. | `CREATE TABLE IF NOT EXISTS` silently skipped adding `bookings_no_overlap_excl` (`EXCLUDE USING gist`) to pre-existing `v0.1.0` table; unit tests checked DDL strings rather than live catalog state. | **CAPA-001** |

---

## Detailed Records

### BUG-001: Silent DDL Schema Drift on `CREATE TABLE IF NOT EXISTS` (`hostel-ops`, CR-007)
- **Symptom:** Running `test_concurrent_overlapping_bookings_enforced_by_rhino_gist` against `rhino` (`127.0.0.1:15432`) produced `2` committed bookings instead of `1` commit + `1` `psycopg.errors.ExclusionViolation` (`23P01`).
- **Root Cause:** In `CR-004` (`v0.2.0`), `CONSTRAINT bookings_no_overlap_excl` was placed inside `CREATE TABLE IF NOT EXISTS bookings`. On stateful `rhino`, `bookings` already existed from `v0.1.0`, so PostgreSQL ignored the new constraint definition without error.
- **Fix:** Added an idempotent `DO $$ ... IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'bookings_no_overlap_excl') THEN ALTER TABLE bookings ADD CONSTRAINT ... $$` block in `src/hostel_ops/storage.py`.
- **Regression Evidence:** `tests/test_live_gist_concurrency.py` (`@pytest.mark.integration`) — verified `1 passed` against live `rhino` PostgreSQL.

### CAPA-001: Idempotent DDL Evolution & Stateful Integration Gate
- **Scope:** All PostgreSQL / DuckDB persistence layers (`hostel-ops`, `interview-ops`, `sandbox-init`).
- **Preventive Rule 1 (DDL):** Never rely on `CREATE TABLE IF NOT EXISTS` to add constraints, columns, or indexes to existing tables. Every schema invariant must be enforced by an idempotent catalog check (`pg_constraint`, `pg_indexes`, `CREATE INDEX IF NOT EXISTS`).
- **Preventive Rule 2 (Verification):** DDL and concurrency invariants require `@pytest.mark.integration` execution against stateful cluster databases on `rhino`, complementing mocked/in-memory unit tests.

## CAPA-002: Cross-Session Context Drift, Toolchain Mismatch & Language Governance
- **Triggering Incidents:** New release chat sessions guessing unverified Pydantic/MCP schemas, invoking `uv` instead of `.venv/bin/`, pasting `set -e` into interactive shells, and risking Russian text leakage into Git artifacts.
- **Root Cause:** Operational engineering conventions existed only in ephemeral chat history rather than a versioned, machine-checked repository standard.
- **Corrective & Preventive Action (`CR-013`):** Codified `DEVPROCESS.md` across all 4 repositories (`Zero-Orphan Artifact Rule`, `Chat vs. Git Language Split`, `Zero-Guesswork Contract Rule`, and `.venv/bin/` + `./scripts/run_logged.sh` standard), backed by `tests/test_docs_quality.py` (`LANGUAGE_DRIFT_CYRILLIC`).
## CAPA-003: PTY Paste Buffer Truncation, Log Flooding & Scratchpad Hygiene
- **Triggering Incidents (`v0.7.0`):** Multi-line heredoc pastes exceeding ~1.5 KiB were truncated or stripped of leading spaces by the KDE Konsole canonical PTY buffer; unfiltered `ruff` output flooded stdout; a temporary log touched system `/tmp`.
- **Root Cause:** `DEVPROCESS.md` lacked explicit byte/line thresholds (`<= 1.5 KiB` / `<= 35 lines`) and an automated gate verifying `DEVPROCESS.md` invariants.
- **Corrective & Preventive Action (`CR-019`):** Codified **PTY Paste Cap (`<= 35 lines / <= 1.5 KiB`)**, `logs/` summary caps (`<= 15` lines), and zero `/tmp` usage in `DEVPROCESS.md` across all 5 repos, enforced by `tests/test_docs_quality.py`.

## CAPA-004: Cluster-Wide Governance Document Duplication & Drift
- **Triggering Incident (`v0.7.0`):** SHA-256 audit across the 4 dev repositories revealed identical or whitespace-drifting copies of `DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, and `docs/releases/*`.
- **Root Cause:** Cluster-wide governance artifacts were stored inside each product repository instead of the root profile hub `spanskikh/spanskikh`.
- **Corrective & Preventive Action (`CR-020`):** Consolidated `DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, and `docs/releases/*` into `spanskikh/spanskikh` as the Single Source of Truth, removed copies from the 4 dev repos, and enforced anti-duplication (`CLUSTER_DOC_DUPLICATE`) in `tests/test_docs_quality.py`.

### BUG-002: Incomplete Markdown Tree Scope in `LANGUAGE_DRIFT_CYRILLIC` Auditor (`CR-021`)
- **Symptom:** `docs/releases/v0.7.0-refine.md` contained Cyrillic `(Cyrillic 'ty')` and passed `test_repository_documentation_passes_quality_gate` across all 4 dev repos, failing only when audited by `spanskikh/tests/test_profile_quality.py`.
- **Root Cause:** `audit_documentation` iterated over `loaded` (`required_files` only) instead of scanning all repository `*.md` files.
- **Fix:** Extended `audit_documentation` to scan every non-cache `*.md` file in the repository and added the `cyrillic_in_subdoc` counterexample.

## CAPA-005: Full-Tree Markdown Hygiene & Cluster SSoT Enforcement
- **Preventive Rule (`CR-021`):** Every repository documentation gate must scan all tracked `*.md` files recursively for Cyrillic and placeholders, and dev repos must fail with `CLUSTER_DOC_DUPLICATE` if cluster-level governance docs (`DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, `docs/releases/*`) are duplicated locally.

### BUG-003: Unconstrained JSON Mode & Cold-Load ReadTimeout in Live Ollama Rubric Judge (`CR-023`)
- **Symptom:** `_judge_doc_with_ollama` hit `httpx.ReadTimeout` at `60.0s` on cold CPU model load (`qwen2.5-coder:7b`, `5.07 GiB` on `hippo`), and under `"format": "json"` omitted `interviewer_market_value` or exceeded `rationale` `max_length=400`.
- **Root Cause:** Ollama's generic `"format": "json"` constrains JSON syntax rather than JSON Schema fields/lengths, and `timeout=60.0` was shorter than cold GGUF load + prefill on CPU (`i5-9500`).
- **Fix:** Switched `/api/generate` `"format"` to `DocRubricScore.model_json_schema()` (grammar-constrained decoding in `llama.cpp`) with `"options": {"temperature": 0.0}` and `timeout=180.0` across all 4 dev repos.

## CAPA-006: Grammar-Constrained Structured Outputs for All LLM-as-a-Judge Oracles
- **Preventive Rule (`CR-023`):** Never rely on plain `"format": "json"` or prompt-only field hints for Pydantic-validated LLM judges. Always pass `<PydanticModel>.model_json_schema()` to Ollama's structured-output `format` parameter with `temperature=0.0` and CPU-safe timeouts (`>= 180.0s`).

### BUG-004: PEP 610 `file:///home/<user>/...` URI Leakage in CI `CycloneDX` SBOM (`v0.8.0`)
- **Symptom:** GitHub Actions `Verify & CycloneDX SBOM` failed on `test_cyclonedx_sbom_reproducibility_and_hygiene` (`assert '/home/' not in raw`) because `pip install -e ".[dev]"` writes PEP 610 `direct_url.json` (`file:///home/<user>/work/...`) into editable package metadata serialized by `cyclonedx-py environment`.
- **Root Cause:** Editable installs in CI embed runner-specific `file://` paths into `externalReferences` of the generated `CycloneDX` BOM.
- **Fix:** Stripped `file://` `externalReferences` during SBOM serialization in `.github/workflows/ci.yml` and `tests/test_sbom_and_contracts.py` across all 4 dev repositories.

## CAPA-007: Sanitize PEP 610 Local `file://` References in Release SBOM Artifacts
- **Preventive Rule:** Every CI SBOM pipeline and reproducibility test must strip local `file://` `externalReferences` before asserting host-path hygiene (`/home/`, `/Users/`) and publishing SBOM artifacts.

## CAPA-008: Workspace Root Launch & Two-Phase Plan-Then-Edit Gate for Antigravity CLI (`agy`)
- **Triggering Incidents (`v0.9.0` / `CR-027` & `CR-024`):**
  1. Launching `agy` inside a child repository directory stops upward rule discovery at the child `.git` boundary, truncating visibility of the workspace instruction anchor (`~/projects/GEMINI.md`) and Single Source of Truth governance files in `~/projects/spanskikh/`.
  2. Running direct code edits without an upfront read-only inspection pass risks unverified contract assumptions against `models.py`, `contracts.py`, `server.py`, or `docs/releases/vX.Y.Z-refine.md` acceptance criteria (`CAPA-002`).
- **Root Cause:** Multi-repository agentic execution lacked an explicit workspace-root launch rule, tracked symlink topology, and mandatory read-only planning gate prior to file mutation.
- **Corrective & Preventive Action (`CR-027`):**
  1. **Workspace Root Launch (`--add-dir ~/projects`):** Always launch `agy` from `~/projects` (or pass `--add-dir ~/projects`) with `~/projects/GEMINI.md` and `~/projects/AGENTS.md` symlinked to Git-tracked `spanskikh/GEMINI.md`.
  2. **Mandatory Two-Phase Plan-Then-Edit Gate:** Execute a fast read-only Phase 1 plan pass (`agy chat --mode plan --add-dir ~/projects`) to inspect target contracts and acceptance criteria before running Phase 2 edits and verification (`agy chat --mode accept-edits --add-dir ~/projects`).
  3. **Strict HITL Git Gate:** Agents may edit files, run non-mutating git diagnostics (`git status`, `git diff`, `git log`, `git rev-parse`), and run verification gates routed to `logs/`; `git commit`, `git tag`, `git push`, and destructive filesystem commands remain strictly human-only (enforced in `DEVPROCESS.md` and `~/.config/antigravity/settings.json`).

## CAPA-009: Agent Prompt Auditability & Phase-Log Traceability
- **Triggering Incident (`v0.9.0`):** During multi-CR execution (`CR-027`, `CR-024`, `CR-025`, `CR-026`), phase logs were split across repository log directories (`sandbox-init/logs/v0.9.0-cr024-{plan,edit}.log` vs `spanskikh/logs/v0.9.0-cr025-plan.log` and `v0.9.0-cr026-plan.log`), and the exact Phase 1 / Phase 2 CLI prompts were not archived alongside `docs/dev-log/` and release records.
- **Root Cause:** `DEVPROCESS.md` mandated logging linter/typecheck/pytest runs via `./scripts/run_logged.sh` (`CAPA-003`) but did not standardize archival of the exact Phase 1 Plan and Phase 2 Edit/Verify agent prompts and their corresponding `logs/vX.Y.Z-crNNN-{plan,edit}.log` paths.
- **Corrective & Preventive Action (`v0.9.0` Closeout -> `v0.10.0` Gate):**
  1. **Canonical Phase Log Naming (`logs/vX.Y.Z-crNNN-{plan,edit}.log`):** Route every Phase 1 (`--mode plan`) and Phase 2 (`--mode accept-edits`) `agy` invocation to `logs/vX.Y.Z-crNNN-plan.log` and `logs/vX.Y.Z-crNNN-edit.log` in addition to per-tool verification logs (`./scripts/run_logged.sh`).
  2. **Mandatory Prompt & Log Traceability Table:** Document the exact Phase 1 Plan and Phase 2 Edit/Verify prompt summaries, CLI flags, commit SHAs, and phase/verification log artifact paths for every Change Request in `docs/releases/vX.Y.Z-retrospective.md` and `docs/dev-log/` so agent runs remain reproducible and forensically auditable.

### BUG-005: Hardcoded `.venv/bin/python` in `run_integration.sh` on Hosted CI Runner (`sandbox-init`, GitHub Actions run `45188880471`)
- **Symptom:** GitHub Actions CI run `45188880471` failed in `tests/test_topology.py::test_run_integration_script_dry_run` because `scripts/run_integration.sh` hardcoded `TOPOLOGY_PY="${REPO_ROOT}/.venv/bin/python"` (which does not exist on hosted GitHub Actions runners using the global toolcache interpreter), and the dry-run test constructed a restricted `PATH` (`"/usr/bin:/bin"`) that stripped the active Python interpreter directory. In addition, `BUG-005` was initially recorded in `sandbox-init/CHANGELOG.md` without simultaneous registration in `spanskikh/docs/DEFECTS_AND_CAPA.md`.
- **Root Cause:** Shell wrapper script assumed a local `.venv/bin/python` checkout layout instead of supporting an environment override and standard interpreter fallback chain (`PYTHON_BIN -> .venv/bin/python -> python3 -> python`), and defect closeout lacked an explicit rule requiring `spanskikh/docs/DEFECTS_AND_CAPA.md` synchronization before commit/tag.
- **Fix:** Updated `sandbox-init/scripts/run_integration.sh` to resolve `PYTHON_BIN` via `PYTHON_BIN -> .venv/bin/python -> python3 -> python`, updated `test_run_integration_script_dry_run` to pass `PYTHON_BIN=sys.executable` and include `Path(sys.executable).resolve().parent` in `PATH`, and registered `BUG-005` + `CAPA-010..012` in `spanskikh/docs/DEFECTS_AND_CAPA.md` for Patch Release `v0.9.1`.
- **Regression Evidence:** `sandbox-init` `./scripts/run_logged.sh v091_verify` (`53 passed, 3 deselected`) and `PYTHON_BIN=.venv/bin/python3 ./scripts/run_integration.sh --dry-run`.

## CAPA-010: CI Runner Python Interpreter Resolution Fallback & Mandatory Defect Registry Sync (`BUG-005`, GitHub Actions run `45188880471`)
- **Scope:** All shell wrapper scripts (`scripts/*.sh`), CLI subprocess harnesses, and defect closeout workflows across `spanskikh`, `sandbox-init`, `abstract-ops`, `interview-ops`, and `hostel-ops`.
- **Preventive Rule 1 (Interpreter Resolution Fallback):** Shell wrappers invoking Python modules must never hardcode `.venv/bin/python` without fallback. Always resolve the interpreter via the ordered fallback chain `PYTHON_BIN` (if set) -> `${REPO_ROOT}/.venv/bin/python` (if executable) -> `command -v python3` -> `command -v python`, and fail fast with a clear diagnostic on `stderr` if none is available.
- **Preventive Rule 2 (Mandatory SSoT Defect & CAPA Registration):** Every discovered defect (`BUG-XXX`) or process improvement (`CAPA-XXX`) across any cluster repository must be recorded in `spanskikh/docs/DEFECTS_AND_CAPA.md` (both in the `Summary Matrix` and `Detailed Records`) before committing the fix or closing out the release/patch. Mentioning a `BUG-XXX` only in a repository `CHANGELOG.md` without registering it in `spanskikh/docs/DEFECTS_AND_CAPA.md` is a process violation.

## CAPA-011: Synchronize `pyproject.toml` Package Version with Release Tags
- **Triggering Incident (`v0.9.0` / `v0.9.1`):** All four dev repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`) shipped `v0.9.0` code and `CHANGELOG.md` entries while `[project].version` in `pyproject.toml` remained at `"0.8.0"`.
- **Root Cause:** `DEVPROCESS.md` Verification & Closure Gate required updating `CHANGELOG.md` and creating annotated Git tag `vX.Y.Z`, but did not explicitly mandate bumping `version = "X.Y.Z"` in `<repo>/pyproject.toml` whenever a repository changes in a release or patch.
- **Preventive Rule:** Whenever a repository receives code, script, dependency, test, or packaging changes in a release or patch tag `vX.Y.Z`, update `[project].version = "X.Y.Z"` in `<repo>/pyproject.toml` so installed package metadata and `CycloneDX` SBOM root component versions match the Git tag `vX.Y.Z` before tagging.

## CAPA-012: Unified Feature Backlog (`FEAT-XXX`) & Backlog-Driven Release Refinement
- **Triggering Need (`v0.9.1` -> `v0.10.0`):** Previously, new capabilities and process enhancements were drafted directly inside `docs/releases/vX.Y.Z-refine.md` as `CR-XXX` items without a persistent upstream intake backlog linking enhancement requests alongside defects (`BUG-XXX`) and preventive actions (`CAPA-XXX`).
- **Preventive Rule:**
  1. **Canonical Cluster Backlog (`spanskikh/docs/DEFECTS_AND_CAPA.md`):** `spanskikh/docs/DEFECTS_AND_CAPA.md` serves as the unified cluster backlog for defects (`BUG-XXX`), process preventive rules (`CAPA-XXX`), and feature requests (`FEAT-XXX`). Every new product or SDLC enhancement request is first added to the `## Feature Backlog (FEAT-XXX)` section below with an ID, target repositories, summary, and target release status.
  2. **Backlog-Driven Release Refinement (`FEAT-XXX -> CR-XXX`):** During the Release Opening Gate, `docs/releases/vX.Y.Z-refine.md` selects candidate `FEAT-XXX` items (together with any open `BUG-XXX` / `CAPA-XXX` engineering actions) from `spanskikh/docs/DEFECTS_AND_CAPA.md` and decomposes them into formal Change Requests (`CR-XXX`) with explicit `FEAT-XXX <-> CR-XXX` traceability links and Definitions of Done.


### BUG-006: Authoritative DB `clean_state` Bypass in Check-In Gate (`hostel-ops`, `v0.10.1`)
- **Status:** **RESOLVED / VERIFIED (`v0.10.1`)** — `hostel-ops` commit `dc4e07f` (`dc4e07fe0336eefee3a68173fa0e276a1de657a5`), tag `v0.10.1`.
- **Symptom:** Independent Black-Box audit (`2026-11-28`) revealed `audit_hostel_checkin` and `ingest_operator_checkin_note` unpacked `_, bookings = store.fetch_bed_state_and_bookings(...)`, verifying only caller-supplied `event.room_status`, while `commit_verified_checkin` executed unconditional `UPDATE beds SET clean_state = 'DIRTY'`.
- **Root Cause:** Live database `clean_state` was discarded before calling `verify_checkin_event`, and the SQL `UPDATE` lacked an optimistic `WHERE clean_state = 'CLEAN'` guard.
- **Fix:** Passed authoritative `db_room_state` from PostgreSQL into `verify_checkin_event` (enforcing `db_room_state == "CLEAN"` and `event.room_status == db_room_state` with real Z3 `unsat_core()` diagnostics), guarded `commit_verified_checkin` with `WHERE bed_id = %s AND clean_state = 'CLEAN'`, and tightened `test_live_gist_concurrency.py` ledger assertions to the winning `booking_id`.
- **Verification Evidence:** `hostel-ops` (`dc4e07f`, `v0.10.1`): `./scripts/run_logged.sh v0101_ruff` (`0` errors), `v0101_mypy` (`0` issues in `src`), `v0101_pytest` (`31 passed, 2 deselected`, including `tests/test_bug006_clean_state_gate.py`).

### BUG-007: Unverified Job-Description Skill Sneak-In & Date Order Gap (`interview-ops`, `v0.10.1`)
- **Status:** **RESOLVED / VERIFIED (`v0.10.1`)** — `interview-ops` commit `7a7868b` (`7a7868b38346689a265702001a76e18e8d722860`), tag `v0.10.1`.
- **Symptom:** Independent Black-Box audit (`2026-11-28`) found `verify_against_ssot` built `global_vocab` solely from candidate SSOT skills and LLM-supplied `missing_required_skills`, permitting unverified skills from `job_description` sneaked into `bullet_text` to pass as `SAT`, and `ExperienceRecord` / `ResumeClaim` allowed `start_year > end_year`.
- **Root Cause:** Lexical extractor lacked `job_description` vocabulary and canonical tech lexicon inputs, and Pydantic models lacked a `start_year <= end_year` validator.
- **Fix:** Added `CANONICAL_TECH_LEXICON`, `extract_job_description_tokens()`, `job_description` forwarding, longest-match span suppression, sentence-punctuation-safe boundary matching, and real Z3 `assert_and_track` + `unsat_core()` in `verify_against_ssot`, enforced `start_year <= end_year` via Pydantic `@model_validator`, and added `Hypothesis` property + CEGIS failure-path tests.
- **Verification Evidence:** `interview-ops` (`7a7868b`, `v0.10.1`): `./scripts/run_logged.sh v0101_ruff` (`0` errors), `v0101_mypy_all` (`0` issues in 16 files), `v0101_pytest` (`44 passed, 2 deselected`, including `10` new `tests/test_bug007_anti_hallucination.py` tests).

### BUG-008: Incomplete Priority Semantics in Policy Verifier (`abstract-ops`, `v0.10.1`)
- **Status:** **RESOLVED / VERIFIED (`v0.10.1`)** — `abstract-ops` commit `311594e` (`311594e680c2f0def96640adf94bd497fecb15e2`), tag `v0.10.1`.
- **Symptom:** Independent Black-Box audit (`2026-11-28`) showed `verify_policy_ruleset` only checked `ALLOW`/`DENY` collisions at equal priorities (`r1.priority == r2.priority`) and evaluated rule shadowing without accounting for higher-priority opposite-effect rules.
- **Root Cause:** Pairwise checks compared raw rule conditions instead of effective activation under priority precedence.
- **Fix:** Encoded priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`) and real Z3 `unsat_core()` extraction in `src/abstract_ops/verifier.py`, aligned `DEFAULT_MAX_ITERS = 5` across `contracts.py`/`cegis.py`/`server.py`, and separated mock-transport CI benchmark metrics from live LLM CEGIS claims in documentation.
- **Verification Evidence:** `abstract-ops` (`311594e`, `v0.10.1`): `./scripts/run_logged.sh v0101_ruff` (`0` errors), `v0101_mypy` (`0` issues in 16 files), `v0101_pytest` (`47 passed, 1 deselected`, including `tests/test_bug008_priority_semantics.py`).

### BUG-009: Unsynchronized Per-Call `DuckDB` File Connections & Missing Parent Dir (`sandbox-init`, `abstract-ops`, `v0.10.1`)
- **Status:** **RESOLVED / VERIFIED (`v0.10.1`)** — `sandbox-init` commit `aa2bf73` (`aa2bf736aa9659c914f5a2806ad8d06a1204c945`, tag `v0.10.1`) & `abstract-ops` commit `311594e` (`311594e680c2f0def96640adf94bd497fecb15e2`, tag `v0.10.1`).
- **Symptom:** Independent Black-Box audit (`2026-11-28`) identified `duckdb.IOException` lock conflicts under concurrent FastMCP tool calls and missing parent directory errors when `AUDIT_DB_PATH` points outside `/app/data/`.
- **Root Cause:** File-backed `DuckDB` connections were opened per request without `Path(db_path).parent.mkdir(parents=True, exist_ok=True)` or process/thread synchronization.
- **Fix:** Bootstrapped parent directories on store initialization (`:memory:` excluded), serialized file-backed `DuckDB` operations with per-path `threading.Lock` and transient `duckdb.IOException` retry backoff, and added `ThreadPoolExecutor` concurrent-write regression tests.
- **Verification Evidence:** `sandbox-init` (`aa2bf73`, `v0.10.1`: `75 passed, 3 deselected`) & `abstract-ops` (`311594e`, `v0.10.1`: `47 passed, 1 deselected`), both passing `tests/test_bug009_duckdb_concurrency.py`, `ruff` (`0`), and `mypy --strict` (`0`).

### CAPA-014: Mandatory Black-Box Audit, Full-Tree `*.py` Hygiene & Honest SMT Claims (`v0.10.1`)
- **Status:** **RESOLVED / VERIFIED (`v0.10.1`)** — Codified in `spanskikh/DEVPROCESS.md` (`Two-Phase Black-Box Audit Gate`) and verified across all 4 product repositories: `hostel-ops` (`dc4e07f`, `v0.10.1`), `interview-ops` (`7a7868b`, `v0.10.1`), `abstract-ops` (`311594e`, `v0.10.1`), and `sandbox-init` (`aa2bf73`, `v0.10.1`), with Phase B re-audit bundles and portfolio-wide black-box audit bundle generated for `v0.10.1` sign-off.
- **Triggering Incident (`2026-11-28` Black-Box Audit):** Independent zero-context audits across all 4 product repositories uncovered `BUG-006..009`, Russian docstrings in `src/`/`tests/` missed by `*.md`-only scans, 4x duplicated `[0.6.0]` sections in `CHANGELOG.md`, hardcoded `cegis_iterations = 2` in `UAT-2`, ceremonial Z3 ground checks without `unsat_core()` diagnostics, and local-cluster-coupled `Dockerfile`/`docker-compose.yml`/`README.md` setups.
- **Preventive Rules:**
  1. **Mandatory Pre-Major Black-Box Audit:** Execute an isolated two-phase zero-context audit (`create-audit-bundle.sh`: Phase A Discovery -> Patch -> Phase B Verification Re-Audit + Portfolio Hub Audit) across every repository before major release tags (`v0.10.1`, `v1.0.0`).
  2. **Full-Tree `*.py` Cyrillic & Artifact Hygiene Gate:** Extend `test_docs_quality.py` and `test_profile_quality.py` to scan all tracked `*.py` and `*.md` files for Cyrillic characters (`CAPA-002`) and reject duplicate `CHANGELOG.md` release headers (`DUPLICATE_CHANGELOG_HEADER`).
  3. **Authentic SMT Diagnostics & Honest Benchmarking:** Extract real Z3 `unsat_core()` / tracking assertions in verifiers, replace hardcoded UAT/mock metrics with genuine bounded loop execution, and explicitly distinguish mock-transport harnesses from live LLM runs in documentation.
  4. **Standalone Zero-Knowledge Onboarding (`FEAT-011`):** Every product repository must build cleanly from public base images (`python:3.12-slim`, non-root `appuser`) with self-contained `docker-compose.yml`, business-first `README.md`, environment variable tables, and an offline/sample demo command.

---

## Feature Backlog (FEAT-XXX)

Canonical intake register for product and agentic-SDLC feature requests across the `spanskikh` cluster (`CAPA-012`). Items selected during release refinement are linked to their assigned `CR-XXX` and release milestone.

| Feature ID | Track / Scope | Target Repos | Feature Summary & Architectural Value | Target Release / Assigned CR | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **FEAT-001** | Track A (Agentic SDLC) | `sandbox-init`, `spanskikh` | **Automated Pre-Release Audit CLI & `CAPA-009` Phase-Log Gate:** Build `python -m sandbox_init.release_audit` and `./scripts/run_release_audit.sh` verifying Python string literals `<= 85` chars, zero `/home/<user>/` or secret leaks, `pyproject.toml` version sync (`CAPA-011`), `DEFECTS_AND_CAPA.md` registration (`CAPA-010`), `CycloneDX` SBOM parity (`CAPA-007`), `RELEASES.md` <-> `CHANGELOG.md` sync, and `CAPA-009` `logs/vX.Y.Z-crNNN-{plan,edit}.log` completeness. | `v0.10.0` (`CR-028`) | Verified & Released (`v0.10.0`) |
| **FEAT-002** | Track A (Live Oracle Reliability) | `sandbox-init`, all 4 dev repos | **Deterministic `Ollama` CPU Warmup Ping Before `CAPA-006` Live Tests:** Add a preflight keep-alive warmup request for `qwen2.5-coder:7b` and `nomic-embed-text` inside `sandbox_init.topology` / `./scripts/run_integration.sh` so grammar-constrained `@pytest.mark.integration` LLM-as-a-Judge tests never fail on cold GGUF model load into `hippo` RAM. | `v0.10.0` (`CR-028`) | Verified & Released (`v0.10.0`) |
| **FEAT-003** | Track B (Multi-Agent Observability) | `sandbox-init` + all 4 dev repos | **Cross-Agent `OpenTelemetry` / `OpenInference` `trace_id` Propagation:** Generate and propagate W3C / `OpenInference`-compatible `trace_id`, `span_id`, and `parent_span_id` metadata across every `FastMCP` `stdio` Supervisor/Worker hop (`sandbox-init -> abstract-ops -> interview-ops -> hostel-ops`) and persist correlation IDs in `OrchestrationReport` and `DuckDB` / `PostgreSQL` audit records. | `v0.10.0` (`CR-029`) | Verified & Released (`v0.10.0`) |
| **FEAT-004** | Track B (Adversarial AI Safety) | `abstract-ops`, `interview-ops`, `hostel-ops`, `sandbox-init` | **Automated `PyRIT`-Style Adversarial Red-Teaming Gate:** Ship a structured adversarial corpus and runner testing prompt-injection, boundary-overflow, MFA privilege-escalation (`is_external=True, mfa_verified=False`), free-text skill sneak-in (`CR-003`), and zero-sum ledger split-leg evasion across the 4-hop `FastMCP` `stdio` pipeline with `0` false `SAT` escapes. | `v0.10.0` (`CR-030`) | Verified & Released (`v0.10.0`) |
| **FEAT-005** | Track B (Deterministic Replay & Business UAT) | `sandbox-init`, `spanskikh` (`docs/PRODUCT_GUIDE.md`) | **Golden Trace Replay & End-to-End Business UAT Suite:** Provide offline Golden Trace recording/replay verification for deterministic multi-agent `SAT`/`UNSAT` verdicts alongside `tests/test_business_uat.py` (`./scripts/run_business_uat.sh`) validating all 5 executive and operator workflows (`UAT-1..UAT-5`) in `docs/PRODUCT_GUIDE.md`. | `v0.10.0` (`CR-029`, `CR-031`) | Verified & Released (`v0.10.0`) |
| **FEAT-006** | Track A (Agentic SDLC Freeze) | `spanskikh`, `sandbox-init` | **Frozen Auditable Human-Supervised Agentic SDLC Template:** Freeze `DEVPROCESS.md`, `GEMINI.md`, and `CAPA-001..014` governance with an automated SDLC conformance verifier proving zero-orphan `FEAT-XXX -> CR-XXX` traceability, two-phase `agy` execution logs (`CAPA-008`/`CAPA-009`), and HITL Git perimeter enforcement. | `v1.0.0` (`CR-032`) | Refined (`v1.0.0-refine.md`) |
| **FEAT-007** | Track B (Regulatory AI Compliance) | `spanskikh`, `sandbox-init` | **EU AI Act (Art. 9/12/14/15) & ISO/IEC 42001 / 24029 Compliance Mapping Dossier:** Publish `spanskikh/docs/COMPLIANCE_PACK.md` mapping Z3 guardrails, `DuckDB`/`PostgreSQL` audit trails, `PyRIT` red-teaming, and HITL gates to regulatory clauses with automated link and coverage verification. | `v1.0.0` (`CR-033`) | Refined (`v1.0.0-refine.md`) |
| **FEAT-008** | Track B (Signed Evidence Bundle) | `sandbox-init` + all 5 repos | **Cryptographically Hashed SHA-256 Release Evidence Bundle Generator & Verifier:** Ship `python -m sandbox_init.compliance_pack` assembling sanitized `CycloneDX` SBOMs, Golden Traces, red-team reports, Business UAT reports, and release audit results into a tamper-evident SHA-256 bundle (`--verify-bundle`). | `v1.0.0` (`CR-034`) | Refined (`v1.0.0-refine.md`) |
| **FEAT-011** | Track A & B (Zero-Knowledge Onboarding & Remediation) | `hostel-ops` (`dc4e07f`), `interview-ops` (`7a7868b`), `abstract-ops` (`311594e`), `sandbox-init` (`aa2bf73`), `spanskikh` | **Standalone Clean-Slate Containers, Business-First READMEs & Black-Box Remediation (`BUG-006..009`, `CAPA-014`):** Replace private base images with `python:3.12-slim` (non-root `appuser`), ship self-contained `docker-compose.yml`, lead `README.md` with business problem + local Python/Docker setup + env var tables + offline sample demo (`--offline` / `--offline-demo` / `--scenario all`), fix `BUG-006..009`, deduplicate `CHANGELOG.md`, and enforce `CAPA-014`. | `v0.10.1` (Pre-1.0 Hardening Patch) | **RESOLVED / VERIFIED (`v0.10.1`)** — tags `v0.10.1` (`dc4e07f`, `7a7868b`, `311594e`, `aa2bf73`) |
