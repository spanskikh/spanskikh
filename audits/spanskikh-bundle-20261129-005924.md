# Repository Bundle: spanskikh (20261129-005924)

## Directory Tree
```text
.
./CHANGELOG.md
./DEVPROCESS.md
./docs
./docs/ARCHITECTURE.md
./docs/ci
./docs/ci/ci.yml
./docs/DEFECTS_AND_CAPA.md
./docs/dev-log
./docs/dev-log/20261128-224000_v0.10.1_register-blackbox-capa014.py
./docs/PRODUCT_GUIDE.md
./docs/releases
./docs/releases/v0.10.0-refine.md
./docs/releases/v0.10.0-retrospective.md
./docs/releases/v0.3.0-retrospective.md
./docs/releases/v0.4.0-retrospective.md
./docs/releases/v0.5.0-refine.md
./docs/releases/v0.5.0-retrospective.md
./docs/releases/v0.6.0-refine.md
./docs/releases/v0.6.0-retrospective.md
./docs/releases/v0.7.0-refine.md
./docs/releases/v0.7.0-retrospective.md
./docs/releases/v0.8.0-refine.md
./docs/releases/v0.8.0-retrospective.md
./docs/releases/v0.9.0-refine.md
./docs/releases/v0.9.0-retrospective.md
./docs/releases/v1.0.0-refine.md
./GEMINI.md
./.mypy_cache
./.mypy_cache/3.12
./.mypy_cache/3.12/cache.0.db
./.mypy_cache/3.12/cache.10.db
./.mypy_cache/3.12/cache.11.db
./.mypy_cache/3.12/cache.12.db
./.mypy_cache/3.12/cache.13.db
./.mypy_cache/3.12/cache.14.db
./.mypy_cache/3.12/cache.15.db
./.mypy_cache/3.12/cache.1.db
./.mypy_cache/3.12/cache.2.db
./.mypy_cache/3.12/cache.3.db
./.mypy_cache/3.12/cache.4.db
./.mypy_cache/3.12/cache.5.db
./.mypy_cache/3.12/cache.6.db
./.mypy_cache/3.12/cache.7.db
./.mypy_cache/3.12/cache.8.db
./.mypy_cache/3.12/cache.9.db
./.mypy_cache/CACHEDIR.TAG
./.mypy_cache/.gitignore
./pyproject.toml
./.pytest_cache
./.pytest_cache/CACHEDIR.TAG
./.pytest_cache/.gitignore
./.pytest_cache/README.md
./.pytest_cache/v
./.pytest_cache/v/cache
./.pytest_cache/v/cache/lastfailed
./.pytest_cache/v/cache/nodeids
./README.md
./RELEASES.md
./.ruff_cache
./.ruff_cache/0.17.6
./.ruff_cache/0.17.6/2130170639051912914
./.ruff_cache/CACHEDIR.TAG
./.ruff_cache/.gitignore
./scripts
./scripts/run_logged.sh
./tests
./tests/__pycache__
./tests/__pycache__/test_profile_quality.cpython-314.pyc
./tests/__pycache__/test_profile_quality.cpython-314-pytest-9.2.0.pyc
./tests/test_profile_quality.py
```

## Files

---
### File: `CHANGELOG.md`
```md
# Changelog

All notable governance, architecture, and cross-cluster release milestones for the `spanskikh/spanskikh` Single Source of Truth (SSoT) portfolio hub are documented in this file.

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

```

---
### File: `DEVPROCESS.md`
```md
# Engineering & AI-Assisted Development Process (`DEVPROCESS.md`)

Normative standard governing release lifecycle, traceability, document roles, quality gates, and human-AI collaboration across `spanskikh/spanskikh` (Single Source of Truth) and dev repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`).

---

## 1. Traceability & Zero-Orphan Artifact Rule
- **Mandatory Change Request (`CR-XXX`) & Backlog-Driven Refinement (`FEAT-XXX`, `CAPA-012`):** No code, test, or process document may enter `main` without an assigned `CR-XXX` registered in `RELEASES.md` and `docs/releases/vX.Y.Z-refine.md`. New product and SDLC feature requests are first logged as `FEAT-XXX` entries in the unified cluster backlog inside `spanskikh/docs/DEFECTS_AND_CAPA.md` (alongside `BUG-XXX` and `CAPA-XXX`); each release refinement (`docs/releases/vX.Y.Z-refine.md`) pulls candidate `FEAT-XXX` items from that backlog and decomposes them into formal `CR-XXX` specifications.
- **Defect & CAPA Registry Rule (`BUG-XXX` / `CAPA-XXX`, `CAPA-010`):** Any discovered defect or recurring process failure halts new feature work until root cause, regression test, and cross-repo preventive rule are logged in `spanskikh/docs/DEFECTS_AND_CAPA.md`. Every discovered `BUG-XXX` and `CAPA-XXX` must be registered in `spanskikh/docs/DEFECTS_AND_CAPA.md` before committing or closing out a release/patch (never in a repository `CHANGELOG.md` alone), and all shell wrappers must resolve `PYTHON_BIN -> .venv/bin/python -> python3 -> python` for hosted CI runner compatibility.
- **Package Version Synchronization (`pyproject.toml`, `CAPA-011`) & Git Tagging:** Whenever a repository receives code, script, dependency, test, or packaging changes in a release or patch (`vX.Y.Z`), update `[project].version = "X.Y.Z"` in `<repo>/pyproject.toml` to match `vX.Y.Z` before tagging. Develop on `feat/cr-XXX-<slug>`, merge via `git merge --no-ff --no-edit`, and tag releases with `git -c tag.gpgSign=false tag -a vX.Y.Z -m "Release vX.Y.Z: CR-AAA..CR-BBB"`.

---

## 2. Release Lifecycle & Scrum Gates (`1 Release = 1 Chat Session`)
1. **Opening Gate (`Retro` + `Refine` + `RELEASES.md`):**
   - Author `docs/releases/v{prev}-retrospective.md` with four required sections: `Lessons Learned`, `Rejected Ideas`, `Unlucky Probe-Runs`, and `Release Chat Digest`.
   - Select target `FEAT-XXX` backlog items (and any open `BUG-XXX` / `CAPA-XXX` actions) from `docs/DEFECTS_AND_CAPA.md` (`CAPA-012`) and author `docs/releases/vX.Y.Z-refine.md` decomposing planned `CR-XXX` items, `FEAT-XXX` links, architectural learning value, and formal `Definition of Done (DoD)`.
   - Register release **Business Goal** and CR contribution rows in `RELEASES.md`.
2. **Execution Gate (`CR-XXX`):**
   - Persist incremental scripts/patches in `docs/dev-log/YYYYMMDD-HHMMSS_<cr-id>_<slug>.(sh|py|patch)` with an explicit `# Target: <relative_path>` header.
3. **Verification & Closure Gate:**
   - Execute checks via `./scripts/run_logged.sh <task> -- <cmd>` (`.venv/bin/ruff check src tests`, `.venv/bin/mypy src tests --strict`, `.venv/bin/pytest -v -m "not integration"`).
   - Verify that every discovered `BUG-XXX` / `CAPA-XXX` is registered in `spanskikh/docs/DEFECTS_AND_CAPA.md` (`CAPA-010`) and that `[project].version` in `<repo>/pyproject.toml` matches `X.Y.Z` for every modified repository (`CAPA-011`).
   - **Two-Phase Black-Box Audit Gate (`CAPA-014`):** Before tagging/pushing major or hardening releases (`v0.10.x` / `v1.0.0`), execute a two-phase zero-context audit:
     - **Phase A (Discovery Audit):** Generate an isolated audit bundle (`create-audit-bundle.sh`) for each repository and run a zero-context black-box review to uncover latent logic, concurrency, container, or hygiene defects (`BUG-XXX` / `CAPA-XXX`).
     - **Phase B (Verification Re-Audit):** After patching all discovered defects, regenerate every repository bundle from the patched state and run a second zero-context black-box audit confirming zero regressions and full resolution of all `docs/DEFECTS_AND_CAPA.md` items, followed by a portfolio-wide black-box audit of `spanskikh/spanskikh` before public push.
   - Record verified metrics and log artifact paths in `CHANGELOG.md`, tag `vX.Y.Z`, and push `main` + tags.

---

## 3. Language & Document Role Policy
- **Chat vs. Git Language Split:** Interactive chat discussions with AI collaborators may be conducted in Russian or English, but **all Git-tracked files** (code, docstrings, comments, `README.md`, `RELEASES.md`, `CHANGELOG.md`, `DEVPROCESS.md`, `docs/releases/*`, `docs/dev-log/*`) must be written **strictly in English** (enforced by `LANGUAGE_DRIFT_CYRILLIC` in `tests/test_docs_quality.py`).
- **Public Showcase (`README.md`, `RELEASES.md`, `CHANGELOG.md`, `DEVPROCESS.md`, `docs/ARCHITECTURE.md`, `docs/DEFECTS_AND_CAPA.md`):** Enforced by deterministic AST/Markdown checks + 9 seeded mutation counterexamples + local `Ollama` rubric (`>= 4/5`).
- **Forensic Audit (`docs/releases/*`, `docs/dev-log/*`):** Versioned in Git for engineering due diligence.
- **Ephemeral Execution Logs (`logs/YYYYMMDD-HHMMSS_<task>.{stdout,stderr,log}`):** Gitignored (`logs/`); verified by `tests/test_run_logged.py`.

---

## 4. Tooling, Shell Safety & AI-Collaboration Protocol
- **Workspace Instruction Anchor (`CAPA-008`):** `spanskikh/GEMINI.md` (symlinked at `~/projects/GEMINI.md` and `~/projects/AGENTS.md`) serves as the workspace-wide context router pointing back to `spanskikh/DEVPROCESS.md` as Single Source of Truth (SSoT).
- **Primary Coding & Verification Agent (`CR-027`):** Antigravity CLI (`agy` v1.5.13, FastMCP-native) is the primary coding and verification agent across the cluster. User-level command allow/deny permissions are enforced in `~/.config/antigravity/settings.json`.
- **Workspace Root Launch (`--add-dir ~/projects`, `CAPA-008`):** Always launch `agy` from `~/projects` (or pass `--add-dir ~/projects`) so the agent loads `~/projects/GEMINI.md`, accesses SSoT governance files in `spanskikh/`, and edits target dev repositories without workspace-boundary truncation at child `.git` directories.
- **Two-Phase Plan-Then-Edit Gate (`CAPA-008`) & Prompt/Log Archival (`CAPA-009`):** Every code Change Request (`CR-NNN`) must execute in two logged phases with both phase prompts and log paths (`logs/vX.Y.Z-crNNN-{plan,edit}.log`) archived in the release retrospective (`docs/releases/vX.Y.Z-retrospective.md`) and `docs/dev-log/`:
  1. **Phase 1 — Read-Only Plan & Contract Audit (`--mode plan`):** Inspect `DEVPROCESS.md`, `docs/releases/vX.Y.Z-refine.md`, and target contracts (`models.py`, `contracts.py`, `server.py`, existing tests per `CAPA-002`) without mutating files:
     ```bash
     agy chat --mode plan --add-dir ~/projects \
       "Read spanskikh/DEVPROCESS.md, docs/releases/vX.Y.Z-refine.md, and <repo>/{src,tests}. Produce a concise file-by-file plan and verification checklist for CR-NNN without editing files." \
       > logs/vX.Y.Z-crNNN-plan.log 2>&1
     ```
  2. **Phase 2 — Accept-Edits Implementation & Logged Verification (`--mode accept-edits`):** Execute the approved plan, enforce string literals `<= 85` chars, record `docs/dev-log/` artifact, run verification gates via `./scripts/run_logged.sh`, and stop at the HITL Git boundary:
     ```bash
     agy chat --mode accept-edits --add-dir ~/projects \
       "Execute approved CR-NNN plan in <repo> under spanskikh/DEVPROCESS.md: implement modules/tests (strings <= 85 chars), add docs/dev-log/ artifact, run ruff/mypy --strict/pytest via ./scripts/run_logged.sh, update CHANGELOG.md, and print git status + git diff --stat (HITL Gate: do NOT run git commit, git tag, or git push)." \
       > logs/vX.Y.Z-crNNN-edit.log 2>&1
     ```
- **Deferred & Scoped Tools:** `Aider` is deferred. Local `Ollama` is restricted strictly to domain/business features and grammar-constrained LLM-as-a-Judge evaluation (`CAPA-006`: `<PydanticModel>.model_json_schema()`, `temperature=0.0`, `timeout >= 180.0s`).
- **Human-in-the-Loop (HITL) Git Gate (`CAPA-008`):** Agents edit files, run non-mutating git inspection (`git status`, `git diff`, `git log`, `git rev-parse`), and execute verification checks (`ruff`, `mypy --strict`, `pytest` routed to `logs/`). The explicit manual human perimeter covers `git diff` review, `git commit`, `git tag`, `git push`, and final release sign-off (mutating git and destructive shell commands are also denied to agents in `~/.config/antigravity/settings.json`).
- **FastMCP `stdio` Conventions (`agy mcp`):** Register and inspect local `FastMCP` `stdio` servers via `agy mcp add|list|enable|disable|remove` (global config `~/.gemini/config/mcp_config.json`; flags precede `<name>`). `stdio` servers must never pollute `stdout` with non-JSON-RPC logs; route diagnostics to `stderr` or `logs/`.
- **Local Toolchain & Workspace Scratchpad:** Always use `.venv/bin/ruff`, `.venv/bin/mypy --strict`, and `.venv/bin/pytest` inside each repository (never paid cloud APIs). Place temporary helper scripts in `~/projects/tmp/` rather than system `/tmp`.
- **Interactive Shell Hygiene:** Never paste `set -e` into multi-line interactive `bash` commands (use `|| break` in loops). Keep `core.pager = "less -FRX"`, `GIT_PAGER=cat`, and `GH_PAGER=cat` (`gh config set pager cat`).
- **Zero-Guesswork Contract Rule:** Never guess Pydantic field names or `@mcp.tool()` signatures; inspect `models.py` and `server.py` first before writing tests.
- **Compact Exchange Protocol:** Deliver new modules/tests as clean code blocks with `Target: <relative_path>` headers rather than giant shell heredocs, and paste only compact 5–10 line summaries from `logs/*.log` into chat.
- **PTY Paste & Indentation Safety (`<= 35 lines / <= 1.5 KiB`):** Never paste multi-line blocks exceeding 35 lines or 1.5 KiB into an interactive terminal; split payloads into atomic chunks <= 1.5 KiB.
- **Log Routing & Summary Cap (`<= 15 lines`):** Route all linter, `mypy`, and `pytest` outputs into `logs/YYYYMMDD-HHMMSS_<task>.log` and never touch system `/tmp`; print at most 15 tail lines to stdout.
- **SBOM & Path Hygiene (`CAPA-007`):** Strip PEP 610 local `file://` `externalReferences` from `CycloneDX` SBOM outputs before asserting path hygiene or publishing artifacts. Zero hardcoded `/home/<user>/` paths in tracked files or generated artifacts.

---

## 5. Two-Track Agentic Roadmap (Track A & Track B)
- **Track A — Agentic SDLC (How We Build & Verify):**
  - `v0.9.0`: Workspace instruction anchor `~/projects/GEMINI.md` (+ `AGENTS.md` symlink), `agy` v1.5.13 (`FastMCP`-native) as primary agent (`Aider` deferred; `Ollama` restricted to domain/business features), and HITL Git gate enforced via `DEVPROCESS.md` and `~/.config/antigravity/settings.json`.
  - `v0.10.0`: Autonomous pre-release audit checks (Python string literals `<= 85` chars, path hygiene, SBOM drift, `RELEASES.md` sync) and minimal-counterexample drafting for `docs/DEFECTS_AND_CAPA.md`.
  - `v1.0.0`: Frozen, auditable human-supervised agentic SDLC template.
- **Track B — Product Agentic Architecture (What the Cluster Ships):**
  - `v0.9.0` (Last Feature Release): `CR-024` (topology-aware integration runner), `CR-025` (`FastMCP` Supervisor/Worker chain across all 4 dev repos), `CR-026` (shared `CycloneDX` PEP 610 `file://` sanitizer CLI).
  - `v0.10.0` (Harden & Observability): Cross-agent `OpenTelemetry`/`OpenInference` `trace_id`, `PyRIT` adversarial red-teaming gates, and Golden Trace replay.
  - `v1.0.0` (Compliance Pack): Signed Release Evidence Bundle (`EU AI Act` Art. 9/12/14/15, `ISO/IEC 42001`, `ISO/IEC 24029`).
  - `v1.X.X` (Domain Agents): Autonomous background agents inside the 4 domain apps after `v1.0.0` freeze.

---

## Non-Interactive CLI Execution (No Pagers in Automation)
- All automated shell loops, verification scripts, and `run_logged.sh` invocations **must** disable interactive terminal pagers (`less`/`more`) by setting `PAGER=cat`, `GIT_PAGER=cat`, and `GH_PAGER=cat` (`gh config set pager cat`) (or passing explicit `--no-pager` / `--json ... --jq ...` flags) so non-TTY and scripted runs never block or truncate stdout.

## Release Session Isolation & Bootstrap Handoff

- **One Release = One Dedicated Chat Session:** Every major/minor release cycle (`vX.Y.0`) MUST be executed in a fresh, dedicated assistant session to prevent context window drift and stale state leakage across releases.
- **Release Closure Prerequisite:** Before starting a new release session, the previous release MUST be closed with `docs/releases/vX.Y.Z-retrospective.md` and `docs/releases/vX.(Y+1).0-refine.md` committed and verified against offline documentation and release-hygiene gates (`pytest -m "not integration"`).
- **Mandatory Bootstrap Prompt in `vX.Y.Z-refine.md`:** Every `docs/releases/vX.Y.Z-refine.md` file MUST include a self-contained `## Next-Session Bootstrap Prompt` section containing exact repository state, verified baselines, architectural constraints, and first-step execution instructions so a fresh session can resume without guesswork.
- Keep Python string literals `<= 85` characters in patches (`ruff format` does not wrap long string literals, causing `E501 > 100`).

```

---
### File: `docs/ARCHITECTURE.md`
```md
# Neuro-Symbolic Verification Cluster Architecture (`v0.10.1`)

System architecture specification for the **`spanskikh`** 5-repository neuro-symbolic AI verification portfolio: one Single Source of Truth (SSoT) governance hub (`spanskikh/spanskikh`) plus four interoperable `FastMCP` `stdio` verification products (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`).

---

## 1. Architectural Thesis: Untrusted Neural Proposers, Deterministic Symbolic Oracles

Probabilistic LLM agents cannot self-certify safety, security, accounting, or data-integrity invariants. Across all four product repositories, this portfolio enforces a strict architectural separation:

1. **Untrusted Proposal Synthesis Layer:** Local LLMs (`Ollama` running `qwen2.5-coder:7b` and `nomic-embed-text` with `Pydantic v2` JSON Schema grammar-constrained decoding, `temperature=0.0`)—or deterministic `httpx.MockTransport` harnesses during offline CI—propose structured candidate artifacts.
2. **Schema & Structural Contract Boundary (`Pydantic v2`):** Rejects malformed payloads, type drift, invalid ranges, and chronological inversions (`start_year > end_year`, `BUG-007`) before symbolic solving begins.
3. **Formal Symbolic & Storage Oracles (`Z3` SMT + Relational Constraints):**
   - `Z3` theorem proving (`assert_and_track` + real `unsat_core()` extraction + counterexample models) mathematically decides acceptance (`SAT`) or rejection (`UNSAT`).
   - Bounded **Counterexample-Guided Inductive Synthesis (`CEGIS`)** feeds minimal counterexamples back to the proposer until convergence or fail-closed termination.
   - Relational storage engines (`PostgreSQL` `btree_gist` range exclusion `23P01` + optimistic `WHERE clean_state = 'CLEAN'` SQL guards, `BUG-001` / `BUG-006`) and thread-safe embedded `DuckDB` audit stores (per-path `threading.Lock` + retry backoff, `BUG-009`) backstop concurrent execution.
4. **Protocol & Supply-Chain Perimeter (`FastMCP` `stdio` + `CycloneDX` SBOM):** Every domain verifier exposes typed JSON-RPC tools over `FastMCP` `stdio` with cluster-wide 12-tool namespace disjointness, W3C `trace_id` / `OpenInference` correlation (`CR-029`), and PEP 610 sanitized `CycloneDX` SBOM provenance (`CAPA-007`).

---

## 2. System Topology & 4-Hop `FastMCP` `stdio` Supervisor Chain

```mermaid
flowchart TB
    HUB["spanskikh/spanskikh (v0.10.1)\nGovernance SSoT: DEVPROCESS, RELEASES, DEFECTS_AND_CAPA, ARCHITECTURE"]

    subgraph CLUSTER["4-Hop FastMCP stdio Verification Pipeline (12 Disjoint Tools, W3C trace_id)"]
        A1["A1: sandbox-init (aa2bf73)\nSupervisor Orchestrator, Z3 Capacity Solver,\nRelease Audit CLI, PyRIT Red-Team, SBOM Sanitizer"]
        B1["B1: abstract-ops (311594e)\nZ3 Priority-Ordered Policy Auditor\n& Bounded CEGIS Repair"]
        C1["C1: interview-ops (7a7868b)\nHybrid RRF Retrieval & Z3 Free-Text\nAnti-Hallucination Fact Guard"]
        D1["D1: hostel-ops (dc4e07f)\nZ3 Triple-Entry Ledger, Clean-State Gate\n& PostgreSQL btree_gist (23P01)"]
        A1 -->|"Hop 1 -> Hop 2 (TRACEPARENT)"| B1
        B1 -->|"Hop 2 -> Hop 3 (SAT Gate)"| C1
        C1 -->|"Hop 3 -> Hop 4 (SAT Gate)"| D1
    end

    HUB -.->|"Governs CAPA-001..014 & Release Gates"| A1
    HUB -.->|"Governs CAPA-001..014 & Release Gates"| B1
    HUB -.->|"Governs CAPA-001..014 & Release Gates"| C1
    HUB -.->|"Governs CAPA-001..014 & Release Gates"| D1
```

### 2.1 FastMCP Tool Namespace Disjointness (`12` Tools Across `4` Servers)

| Repository | `FastMCP` Tools (`stdio`, JSON-RPC) | Formal Oracle & Persistence |
| :--- | :--- | :--- |
| **`sandbox-init`** (`v0.10.1`) | `check_cluster_allocation`, `check_cluster_plan`, `synthesize_valid_allocation`, `record_node_memory_telemetry` | `Z3` linear/implication RAM solver (`24 GiB` / `16 GiB`, anti-affinity), `/proc/meminfo`, thread-safe `DuckDB` (`BUG-009`) |
| **`abstract-ops`** (`v0.10.1`) | `audit_policy_ruleset`, `synthesize_verified_policy` | `Z3` priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`, `BUG-008`), `unsat_core()`, `CEGIS` (`max_iters=5`), thread-safe `DuckDB` (`BUG-009`) |
| **`interview-ops`** (`v0.10.1`) | `hybrid_search_ssot`, `generate_verified_cv_claims`, `audit_cv_proposal` | Hybrid `RRF` (`k=60`, `pgvector` + `tsvector` or `InMemoryHybridEngine`), `Z3` referential/date/lexical skill guard (`BUG-007`), `unsat_core()`, `DuckDB` IR telemetry |
| **`hostel-ops`** (`v0.10.1`) | `audit_hostel_checkin`, `ingest_operator_checkin_note`, `mark_bed_cleaned` | `Z3` zero-sum triple-entry conservation + authoritative DB `clean_state` gate (`BUG-006`) + `unsat_core()`, `PostgreSQL` `btree_gist` (`23P01`, `BUG-001`) |

---

## 3. Dual Deployment Modes: Standalone Offline (`FEAT-011`) vs. Two-Node Live Cluster

Every product repository supports two clearly separated execution modes (`CAPA-014` / `FEAT-011`):

| Execution Mode | Runtime Footprint | Dependencies | What Is Verified |
| :--- | :--- | :--- | :--- |
| **Standalone Offline & CI Mode (`FEAT-011`)** | Single laptop or GitHub Actions runner (`python:3.12-slim` non-root `appuser` Docker image or local Python `>= 3.12` venv) | **Zero paid API keys, zero `Ollama`, zero external DB** (`httpx.MockTransport`, `InMemoryHybridEngine`, embedded `DuckDB`) | Real `Z3` SMT proofs & `unsat_core()`, `Hypothesis` property fuzzing, `FastMCP` `stdio` JSON-RPC contracts, `ThreadPoolExecutor` `DuckDB` concurrency (`BUG-009`), `25/25` `PyRIT`-style adversarial blocks (`CR-030`), `5/5` Golden Trace replays (`CR-029`), `5/5` Business UAT (`CR-031`), `CycloneDX` SBOM hygiene (`CAPA-007`), and `*.md`/`*.py` quality gates (`197` offline product tests + hub checks). |
| **Two-Node Local Cluster Mode (`hippo` + `rhino`)** | `hippo` (`24 GiB` RAM: `Ollama` `qwen2.5-coder:7b` + `nomic-embed-text` + agent host) <-> SSH tunnel (`127.0.0.1:15432`) <-> `rhino` (`16 GiB` RAM: `PostgreSQL` + `pgvector` + `btree_gist`) | Local `Ollama` daemon + live `PostgreSQL` (`sandbox_init.topology` auto-detects host vs. container endpoints) | Live `pgvector` + `tsvector` RRF benchmark (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.22 ms`), live barrier-concurrency `PostgreSQL btree_gist` `23P01` `ExclusionViolation` (`BUG-001`), live `/proc/meminfo` headroom telemetry, and grammar-constrained live `Ollama` LLM-as-a-Judge doc rubrics (`CAPA-006`). |

> **Honest Benchmarking Principle (`CAPA-014`):** Offline CI suites prove **verifier soundness, solver semantics, concurrency safety, protocol contracts, and loop plumbing** deterministically using real `Z3` and mocked LLM HTTP transports. They do not claim to benchmark stochastic live LLM reasoning accuracy; live inference requires the explicit `@pytest.mark.integration` / `--live` modes.

---

## 4. Verification & Governance Control Plane

### 4.1 Single Source of Truth (SSoT) & Anti-Duplication (`CAPA-004`, `CAPA-005`, `CAPA-008`)
- `spanskikh/spanskikh` is the canonical owner of [`DEVPROCESS.md`](../DEVPROCESS.md), [`RELEASES.md`](../RELEASES.md), [`docs/DEFECTS_AND_CAPA.md`](DEFECTS_AND_CAPA.md), [`docs/PRODUCT_GUIDE.md`](PRODUCT_GUIDE.md), [`GEMINI.md`](../GEMINI.md), and `docs/releases/*`.
- Product repositories are prevented by automated tests (`CLUSTER_DOC_DUPLICATE`) from keeping local copies of cluster governance files.
- Workspace instruction anchor `~/projects/GEMINI.md` (and `AGENTS.md` symlink) routes Antigravity CLI (`agy`) sessions to `spanskikh/DEVPROCESS.md`, enforcing the two-phase `--mode plan` -> `--mode accept-edits` gate (`CAPA-008`, `CAPA-009`) and strict Human-in-the-Loop (HITL) Git boundaries (`git commit`, `git tag`, `git push` are strictly human-executed).

### 4.2 Two-Phase Black-Box Audit Gate (`CAPA-014`)
Before major or hardening releases (`v0.10.1`, `v1.0.0`), the portfolio executes an adversarial two-phase zero-context audit cycle:
1. **Phase A — Discovery Audit:** Package each repository into an isolated bundle (`create-audit-bundle.sh`) and audit with zero author context from two lenses: *Prospective End-User (30-Second Value & Clean-Slate Reproducibility)* and *Senior Hiring Manager / Staff AI QA Architect (Marketing-to-Code Drift & Test Rigor)*. In `v0.10.1`, Phase A uncovered `BUG-006..009`, `*.py` docstring language drift, duplicate `CHANGELOG.md` headers, and container coupling.
2. **Phase B — Verification Re-Audit & Portfolio Audit:** Patch all findings with regression/property tests, tag `v0.10.1`, regenerate fresh repository bundles from the patched commits, and run a standalone portfolio-wide black-box audit of `spanskikh/spanskikh` confirming cross-repo narrative, version (`v0.10.1`), link, and governance alignment.

---

## 5. Regulatory & Quality Standards Alignment

| Standard / Framework | Concrete Engineering Control in This Portfolio | Verification Gate |
| :--- | :--- | :--- |
| **EU AI Act (Art. 9, 12, 14, 15)** | Closed-loop risk/CAPA register (`DEFECTS_AND_CAPA.md`), W3C `trace_id` + `DuckDB` audit logs (`CR-029`), HITL Git gate (`CAPA-008`), Z3 formal robustness + `PyRIT` red-teaming (`CR-030`). | `tests/test_redteam_gate.py`, `tests/test_trace_and_replay.py`, `sandbox_init.release_audit` |
| **ISO/IEC 42001 & 24029** | Normative AI SDLC (`DEVPROCESS.md`), formal robustness verification (`Z3` + `Hypothesis` fuzzing across `180+` policy specs and `200+` cluster topologies). | `tests/test_adversarial_cegis.py`, `tests/test_cluster_properties.py`, `tests/test_bug007_anti_hallucination.py` |
| **Supply-Chain Provenance (`CycloneDX`)** | Deterministic two-run `CycloneDX` SBOM generation with shared PEP 610 `file://` URI scrubbing (`CR-026` / `CAPA-007`). | `tests/test_sbom_and_contracts.py`, `.github/workflows/ci.yml` |
| **GDPR / BDSG Data Sovereignty** | Zero paid external cloud LLM calls; all inference, embeddings, and audit databases execute locally on user hardware. | `tests/test_release_hygiene.py`, `sandbox_init.release_audit` |

```

---
### File: `docs/ci/ci.yml`
```yml
name: Profile Quality & Hygiene Gate

on:
  push:
    branches: ["main"]
  pull_request:
    branches: ["main"]

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Install QA dependencies
        run: |
          python -m pip install --upgrade pip
          pip install ".[dev]"
      - name: Lint (ruff)
        run: ruff check tests
      - name: Type-check (mypy --strict)
        run: mypy --strict tests
      - name: Run profile quality & hygiene tests
        run: pytest -v

```

---
### File: `docs/DEFECTS_AND_CAPA.md`
```md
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

```

---
### File: `docs/dev-log/20261128-224000_v0.10.1_register-blackbox-capa014.py`
```py
# Target: docs/DEFECTS_AND_CAPA.md
from pathlib import Path

target = Path(__file__).resolve().parents[2] / "docs" / "DEFECTS_AND_CAPA.md"
text = target.read_text(encoding="utf-8")

matrix_anchor = (
    "| **BUG-005** | `sandbox-init` (`CR-024` / `v0.9.1`) | Medium (CI Portability & Registry Drift) |"
)
new_matrix_rows = """| **BUG-009** | `sandbox-init`, `abstract-ops` (`v0.10.1`) | Medium (DuckDB Concurrency & Path Init) | Opening per-request `duckdb.connect()` file handles without locking or `mkdir(parents=True)` causes `duckdb.IOException` under concurrent MCP calls or missing directories. | Unsynchronized per-call `duckdb.connect()` without directory bootstrap or thread lock. | **CAPA-014** |
| **BUG-008** | `abstract-ops` (`v0.10.1`) | High (Unsound Z3 Priority Semantics) | Pairwise `ALLOW`/`DENY` conflict check ran only when `r1.priority == r2.priority`, and shadowing ignored intermediate opposite-effect rules. | Z3 verifier modeled rules independently rather than priority-ordered effective activation. | **CAPA-014** |
| **BUG-007** | `interview-ops` (`v0.10.1`) | High (Anti-Hallucination Bypass) | `global_vocab` only indexed candidate SSOT skills and LLM-reported `missing_required_skills`, allowing unverified `job_description` skills sneaked into `bullet_text` to pass as `SAT`; `start_year <= end_year` was unvalidated. | Lexical guard omitted `job_description` tokens and canonical skill lexicon; Pydantic lacked date-order validator. | **CAPA-014** |
| **BUG-006** | `hostel-ops` (`v0.10.1`) | High (DB State Bypass / TOCTOU) | `audit_hostel_checkin` and `ingest_operator_checkin_note` discarded live PostgreSQL `clean_state`, trusting caller-supplied `event.room_status`, and `commit_verified_checkin` updated `clean_state` without `WHERE clean_state = 'CLEAN'`. | Authoritative DB bed state was unpacked as `_` instead of passed into Z3 and guarded in SQL `UPDATE`. | **CAPA-014** |
"""
text = text.replace(matrix_anchor, new_matrix_rows + matrix_anchor, 1)

details_anchor = "\n---\n\n## Feature Backlog (FEAT-XXX)"
new_details_block = """

### BUG-006: Authoritative DB `clean_state` Bypass in Check-In Gate (`hostel-ops`, `v0.10.1`)
- **Symptom:** Independent Black-Box audit (`2026-11-28`) revealed `audit_hostel_checkin` and `ingest_operator_checkin_note` unpacked `_, bookings = store.fetch_bed_state_and_bookings(...)`, verifying only caller-supplied `event.room_status`, while `commit_verified_checkin` executed unconditional `UPDATE beds SET clean_state = 'DIRTY'`.
- **Root Cause:** Live database `clean_state` was discarded before calling `verify_checkin_event`, and the SQL `UPDATE` lacked an optimistic `WHERE clean_state = 'CLEAN'` guard.
- **Fix:** Pass authoritative `db_room_state` from PostgreSQL into `verify_checkin_event` (enforcing `db_room_state == "CLEAN"` and `event.room_status == db_room_state`), guard `commit_verified_checkin` with `WHERE bed_id = %s AND clean_state = 'CLEAN'`, and tighten `test_live_gist_concurrency.py` ledger assertions to the winning `booking_id`.

### BUG-007: Unverified Job-Description Skill Sneak-In & Date Order Gap (`interview-ops`, `v0.10.1`)
- **Symptom:** Independent Black-Box audit (`2026-11-28`) found `verify_against_ssot` built `global_vocab` solely from candidate SSOT skills and LLM-supplied `missing_required_skills`, permitting unverified skills from `job_description` sneaked into `bullet_text` to pass as `SAT`, and `ExperienceRecord` / `ResumeClaim` allowed `start_year > end_year`.
- **Root Cause:** Lexical extractor lacked `job_description` vocabulary and canonical tech lexicon inputs, and Pydantic models lacked a `start_year <= end_year` validator.
- **Fix:** Pass `job_description` and canonical tech lexicon into `verify_against_ssot`, enforce `start_year <= end_year` via Pydantic `@model_validator`, and add `Hypothesis` property tests + CEGIS failure-path tests.

### BUG-008: Incomplete Priority Semantics in Policy Verifier (`abstract-ops`, `v0.10.1`)
- **Symptom:** Independent Black-Box audit (`2026-11-28`) showed `verify_policy_ruleset` only checked `ALLOW`/`DENY` collisions at equal priorities (`r1.priority == r2.priority`) and evaluated rule shadowing without accounting for higher-priority opposite-effect rules.
- **Root Cause:** Pairwise checks compared raw rule conditions instead of effective activation under priority precedence.
- **Fix:** Encode priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`) in Z3, separate mock-transport benchmark metrics from live LLM CEGIS claims in documentation, and align `max_iters` defaults.

### BUG-009: Unsynchronized Per-Call `DuckDB` File Connections & Missing Parent Dir (`sandbox-init`, `abstract-ops`, `v0.10.1`)
- **Symptom:** Independent Black-Box audit (`2026-11-28`) identified `duckdb.IOException` lock conflicts under concurrent FastMCP tool calls and missing parent directory errors when `AUDIT_DB_PATH` points outside `/app/data/`.
- **Root Cause:** File-backed `DuckDB` connections were opened per request without `Path(db_path).parent.mkdir(parents=True, exist_ok=True)` or process/thread synchronization.
- **Fix:** Create parent directories on store initialization, serialize file-backed `DuckDB` writes with a `threading.Lock` (with retry backoff), and add concurrent write tests.

### CAPA-014: Mandatory Black-Box Audit, Full-Tree `*.py` Hygiene & Honest SMT Claims (`v0.10.1`)
- **Triggering Incident (`2026-11-28` Black-Box Audit):** Independent zero-context audits across all 4 product repositories uncovered `BUG-006..009`, Russian docstrings in `src/`/`tests/` missed by `*.md`-only scans, 4x duplicated `[0.6.0]` sections in `CHANGELOG.md`, hardcoded `cegis_iterations = 2` in `UAT-2`, ceremonial Z3 ground checks without `unsat_core()` diagnostics, and local-cluster-coupled `Dockerfile`/`docker-compose.yml`/`README.md` setups.
- **Preventive Rules:**
  1. **Mandatory Pre-Major Black-Box Audit:** Execute an isolated zero-context audit (`create-audit-bundle.sh`) across every repository before major release tags (`v1.0.0`).
  2. **Full-Tree `*.py` Cyrillic & Artifact Hygiene Gate:** Extend `test_docs_quality.py` and `release_audit.py` to scan all tracked `*.py` files for Cyrillic characters (`CAPA-002`) and reject duplicate `CHANGELOG.md` release headers.
  3. **Authentic SMT Diagnostics & Honest Benchmarking:** Extract real Z3 `unsat_core()` / tracking assertions in verifiers, replace hardcoded UAT/mock metrics with genuine bounded loop execution, and explicitly distinguish mock-transport harnesses from live LLM runs in documentation.
  4. **Standalone Zero-Knowledge Onboarding (`FEAT-011`):** Every product repository must build cleanly from public base images (`python:3.12-slim`) with self-contained `docker-compose.yml`, business-first `README.md`, environment variable tables, and an offline/sample demo command."""
text = text.replace(details_anchor, new_details_block + details_anchor, 1)

feat_anchor = "\n\n### CAPA-013: Sequential Three-Hats Role Pipeline for `agy` (`v1.0.0` Target)"
new_feat_row = (
    "\n| **FEAT-011** | Track A & B (Zero-Knowledge Onboarding & Remediation) "
    "| All 4 dev repos, `spanskikh` "
    "| **Standalone Clean-Slate Containers, Business-First READMEs & Black-Box Remediation (`BUG-006..009`, `CAPA-014`):** "
    "Replace private base images with `python:3.12-slim`, make `docker-compose.yml` self-contained, lead `README.md` with business problem + local `uv`/`pip` setup + env vars + offline sample demo, fix `BUG-006..009`, deduplicate `CHANGELOG.md`, and enforce `CAPA-014`. "
    "| `v0.10.1` (Pre-1.0 Patch) | Planned (`v0.10.1`) |"
)
text = text.replace(feat_anchor, new_feat_row + feat_anchor, 1)

target.write_text(text, encoding="utf-8")

```

---
### File: `docs/PRODUCT_GUIDE.md`
```md
# Business Product & Practical Use-Case Guide (`v0.10.1`)

Practical executive and operator guide explaining what business problems the four products in the `spanskikh` neuro-symbolic cluster (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`) and their unified `FastMCP` `stdio` Supervisor/Worker pipeline solve today, the operational risks they prevent, how each stakeholder workflow is verified by the automated **End-to-End Business UAT Suite (`UAT-1..UAT-5`, `CR-031`)**, and how engineering managers and operators run them standalone offline (`FEAT-011`) or against a local two-node cluster.

---

## 1. Executive Summary: Why Neuro-Symbolic Verification Matters for Business

Enterprises adopting Large Language Models (LLMs) for infrastructure planning, compliance policy drafting, recruiting/RFP synthesis, or transactional front-desk operations face three recurring failure modes:
1. **Unbounded Hallucinations & Policy Drift:** Standard LLMs output plausible text or JSON that silently violates regulatory rules, fabricates candidate skills, or introduces security backdoors.
2. **Financial & Transactional Corruption:** Allowing an LLM agent to trigger database writes directly can double-book inventory under concurrent traffic (`TOCTOU` races) or post unbalanced accounting entries.
3. **Cloud Cost & Data Sovereignty Risks:** Routing sensitive financial rules, candidate CVs, or operational logs to external paid APIs creates GDPR/BDSG exposure and unpredictable token bills.

The `spanskikh` product suite eliminates these failure modes by treating the local LLM (`Ollama: qwen2.5-coder:7b` + `nomic-embed-text`) strictly as an **untrusted candidate synthesizer**. Every proposal is compiled into **`Pydantic v2` structural contracts**, mathematically proven for consistency by the **`Z3` SMT Theorem Prover** (or repaired via **Counterexample-Guided Inductive Synthesis — `CEGIS`**), correlated with **W3C TraceContext / `OpenInference` `trace_id` spans (`CR-029`)**, hardened against **`PyRIT`-style adversarial red-teaming (`CR-030`)**, and enforced by relational storage constraints (`PostgreSQL btree_gist` and `DuckDB` audit logs) across a zero-cloud, two-node Linux cluster (`hippo` 24 GiB RAM + `rhino` 16 GiB RAM).

---

## 2. End-to-End Multi-Agent Value Chain (`v0.10.1`)

```mermaid
flowchart LR
    SUP["FastMCP Supervisor (sandbox-init/orchestrator.py + W3C trace_id)"]
    P1["1. sandbox-init: Capacity, Audit & SBOM Gate (UAT-1)"]
    P2["2. abstract-ops: RBAC & Underwriting Policy Auditor (UAT-2)"]
    P3["3. interview-ops: Grounded Hybrid RAG & Fact Guard (UAT-3)"]
    P4["4. hostel-ops: Triple-Entry Ledger & Booking Engine (UAT-4)"]
    SUP -->|check_cluster_plan| P1
    P1 -->|SAT + traceparent| P2
    P2 -->|audit_policy_ruleset: SAT| P3
    P3 -->|audit_cv_proposal: SAT| P4
    P4 -->|audit_hostel_checkin: SAT| OUT["Verified Execution + DuckDB Trace & UAT-5 Replay"]
```

| Product Repository | Target Business Function | Core Business Problem Solved | Deterministic Guardrails (`Z3` / DB / `Pydantic`) | Measurable Business Outcome (`v0.10.1`) |
| :--- | :--- | :--- | :--- | :--- |
| **A1: `sandbox-init`** | Infrastructure Capacity, Topology, Pre-Release Audit & SBOM Governance | Prevents server OOM crashes during local AI inference, host/Docker config drift (`CR-024`), cold-load `Ollama` timeouts (`CR-028`), concurrent `DuckDB` lock failures (`BUG-009`), and local path leaks in software bills of materials (`CR-026`). | Z3 linear/implication RAM solver (`24 GiB` / `16 GiB`), `/proc/meminfo` headroom gate, thread-safe `DuckDB` store, AST/git release auditor (`CR-028`), and `CycloneDX` PEP 610 `file://` SBOM sanitizer. | `0` OOM allocation escapes; `5/5` repos pass pre-release audit (`0` violations); `4/4` deterministic `CycloneDX` SBOMs (`75` offline + `3` live tests green; verified by **`UAT-1`**). |
| **B1: `abstract-ops`** | Cybersecurity RBAC & Financial Underwriting Compliance | Prevents unauthorized external access without MFA, contradictory underwriting rules, dead policy logic, unequal-priority shadowing (`BUG-008`), and concurrent `DuckDB` write failures (`BUG-009`). | Z3 SMT priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`), real `unsat_core()`, MFA invariant proof, bounded CEGIS repair (`max_iters=5`), and thread-safe `DuckDB`. | `0` false `SAT` across `180` adversarial/fuzz specs + `25/25` `PyRIT` red-team payloads (`CR-030`); mock-transport CI repair converges in `2` iterations (`47` offline tests green; verified by **`UAT-2`**). |
| **C1: `interview-ops`** | Executive Recruiting, HR Tailoring & RFP Proposal Grounding | Eliminates fabricated candidate skills sneaked in from job descriptions (`BUG-007`), inverted or inflated tenure dates, and unverified resume/RFP claims while transparently reporting skill gaps. | Hybrid `pgvector` + `tsvector` `RRF` retrieval (plus offline `InMemoryHybridEngine`), Pydantic `start_year <= end_year`, Z3 referential/chronological/lexical guards (`BUG-007`), and real `unsat_core()`. | Live `Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.22 ms`; `100%` of fabricated skills/years blocked (`44` offline tests green; verified by **`UAT-3`**). |
| **D1: `hostel-ops`** | Hospitality Check-In Operations, Housekeeping & Accounting | Prevents double-booked beds under concurrent check-ins, check-ins into uncleaned rooms even under spoofed caller payloads (`BUG-006`), and unbalanced financial ledger postings. | Z3 zero-sum triple-entry conservation (`sum == 0`), authoritative DB `clean_state` gate + `unsat_core()`, optimistic SQL `WHERE clean_state = 'CLEAN'`, and PostgreSQL `btree_gist` (`23P01`). | `0.0%` double-booking escape under concurrent race tests; `100%` balanced ledger transactions (`31` offline tests green; verified by **`UAT-4`**). |

---

## 3. Product Deep-Dives & Practical Workflows

### 3.1 `sandbox-init` — Infrastructure Capacity Planner, Topology Runner & SBOM Sanitizer

- **Who Uses It:** Platform Engineers, DevOps/SRE Teams, and CISO Supply-Chain Auditors.
- **Business Problem:** Running local AI models alongside relational databases on fixed on-premise hardware frequently causes Out-Of-Memory (OOM) outages or build starvation. Additionally, running live integration suites across host workstations and Docker containers normally requires fragile manual `.env` edits, while Python editable installs (`PEP 610`) leak developer workstation paths (`file:///...`) into compliance SBOM artifacts.
- **Practical Workflow (`UAT-1`):**
  1. **Input:** Operator requests a single-node or two-node (`hippo` + `rhino`) memory allocation plan for LLM inference (`h_llm`, `r_llm`), database engines (`h_db`, `r_db`), and OS/build reserve (`h_res`, `r_res`), or invokes the CEGIS synthesizer.
  2. **Deterministic Verification (`Z3` + Telemetry):**
     - Verifies total node caps (`h_llm + h_db + h_res <= 24 GiB` with `h_res >= 4 GiB`; `r_llm + r_db + r_res <= 16 GiB` with `r_res >= 3 GiB`).
     - Enforces workload anti-affinity on `rhino` (`Implies(r_llm > 6, r_db <= 4)`) and cluster-wide build headroom (`>= 4 GiB` free on at least one node).
     - Samples live `/proc/meminfo` via `record_node_memory_telemetry` and persists audit verdicts to `DuckDB`.
  3. **Topology, Warmup, Pre-Release Audit & Supply-Chain Automation (`CR-024`, `CR-026`, `CR-028`):**
     - `sandbox_init.topology` (`./scripts/run_integration.sh`) automatically detects host vs. container runtime, maps container hostnames (`ollama`, `host.docker.internal`, `/app/data/*`) to `127.0.0.1` and local repository data directories, and warms up `qwen2.5-coder:7b` and `nomic-embed-text` (`--warmup-ollama`, `FEAT-002`).
     - `sandbox_init.release_audit` (`./scripts/run_release_audit.sh`, `FEAT-001`) audits all 5 repositories for `<= 85` char Python string literals, host-path/secret hygiene, `pyproject.toml` version parity (`CAPA-011`), `DEFECTS_AND_CAPA.md` registration (`CAPA-010`), and `CAPA-009` phase logs.
     - `sandbox_init.sbom` (`./scripts/sanitize_sbom.sh --all-repos`) strips PEP 610 local `file://` references from `CycloneDX` BOMs across all 4 repositories and verifies zero host-path leakage (`CAPA-007`).
- **Exposed `FastMCP` `stdio` Tools:** `check_cluster_allocation`, `check_cluster_plan`, `synthesize_valid_allocation`, `record_node_memory_telemetry`.

---

### 3.2 `abstract-ops` — Formal RBAC & Financial Underwriting Policy Auditor

- **Who Uses It:** Compliance Officers, Security Architects, and FinTech Underwriting Managers.
- **Business Problem:** When compliance rules or access policies are drafted or updated (by humans or LLMs), subtle logical overlaps allow an external contractor without Multi-Factor Authentication (MFA) to trigger an `ALLOW` rule, or introduce dead/shadowed rules that never fire in production.
- **Practical Workflow (`UAT-2`):**
  1. **Input:** A natural-language policy specification (via `synthesize_verified_policy`) or a structured JSON `RuleSetProposal` containing prioritized `ALLOW`/`DENY` rules over role, transaction amount, external status, and MFA state (via `audit_policy_ruleset`).
  2. **Deterministic Verification (`Z3` + `CEGIS`):**
     - **Dead-Rule Detection:** Proves every rule has a non-empty activation region (`SAT`).
     - **Ambiguity / Collision Detection:** Proves no input vector simultaneously satisfies an `ALLOW` and a `DENY` rule at the same priority level.
     - **Mandatory MFA Security Guardrail:** Mathematically proves `UNSAT` for any state where `is_external == True`, `mfa_verified == False`, and verdict is `ALLOW`.
     - **Subsumption & Shadowing Detector (`CR-002`):** Proves (`UNSAT(e2 and not e1)`) whether a narrower rule is completely masked by a broader rule.
     - If any check fails, Z3 extracts an exact counterexample vector and feeds it back to the local LLM (`CEGIS`), converging on a mathematically verified policy in `<= 2` iterations.
  3. **Business Outcome:** Auditable, conflict-free policy JSON persisted to `DuckDB` before deployment to production policy engines.
- **Exposed `FastMCP` `stdio` Tools:** `audit_policy_ruleset`, `synthesize_verified_policy`.

---

### 3.3 `interview-ops` — Grounded Hybrid RAG & Fact-Checked Proposal Engine

- **Who Uses It:** Technical Recruiters, Consulting Proposal Teams, and HR Operations Managers.
- **Business Problem:** Generative AI tools routinely embellish candidate resumes or consulting proposals by sneaking in unverified keywords from a job description (e.g., adding `"Kubernetes"` or extending employment dates) to match a prompt—exposing firms to background-check failures and contractual misrepresentation.
- **Practical Workflow (`UAT-3`):**
  1. **Input:** A target job description or RFP requirement query submitted to `hybrid_search_ssot`, `generate_verified_cv_claims`, or `audit_cv_proposal`.
  2. **Hybrid Retrieval (`rhino` PostgreSQL `pgvector` + `tsvector`):**
     - Computes 768-dimensional embeddings (`nomic-embed-text` on `hippo`) and executes Reciprocal Rank Fusion (`RRF`, `k=60`) combining semantic vector similarity with exact lexical full-text ranking over Single Source of Truth (SSOT) experience records (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.22 ms`).
  3. **Deterministic Verification (`Z3` + Lexical Entity/Year Guard `CR-003`):**
     - **Referential Grounding:** Every synthesized claim must reference an authentic `source_record_id` from the retrieved SSOT.
     - **Temporal & Entity Lock:** Company name, `start_year`, and `end_year` must match the SSOT record exactly.
     - **Structured & Free-Text Skill Subset Guard:** Both structured `claimed_skills` and any technology tokens or years scanned inside free-text `bullet_text` (`CR-003`) must belong to that role's verified SSOT record. Unverified job requirements are quarantined into `missing_required_skills`.
  4. **Business Outcome:** A fact-checked proposal or CV tailored to the client's requirements paired with an explicit, honest skill-gap disclosure.
- **Exposed `FastMCP` `stdio` Tools:** `hybrid_search_ssot`, `generate_verified_cv_claims`, `audit_cv_proposal`.

---

### 3.4 `hostel-ops` — Triple-Entry Financial Ledger & Anti-Overbooking Engine

- **Who Uses It:** Hospitality Operations Managers, Property Management System (PMS) Integrators, and Financial Controllers.
- **Business Problem:** Front-desk staff often record check-ins, room assignments, and split payments as unstructured notes. Automating these notes with an unguarded LLM risks checking a guest into a dirty bed, double-booking a bed during simultaneous check-in requests, or committing out-of-balance accounting entries.
- **Practical Workflow (`UAT-4`):**
  1. **Input:** An unstructured operator check-in note (via `ingest_operator_checkin_note`) or a structured `CheckInEventProposal` (via `audit_hostel_checkin`), plus housekeeping completion events (`mark_bed_cleaned`).
  2. **Deterministic Verification (`Z3` + PostgreSQL `btree_gist`):**
     - **Triple-Entry Conservation Law:** Z3 proves that the sum of all debit/credit ledger legs equals zero (`sum(amount_cents) == 0`) with strictly positive transaction volume.
     - **Disjoint Stay Intervals:** Z3 verifies that the proposed half-open stay interval `[check_in_day, check_out_day)` does not overlap any existing booking for `bed_id`.
     - **Housekeeping State Guard:** Z3 requires current bed state to be `CLEAN` before allowing check-in.
     - **Database Storage-Engine Backstop (`CAPA-001`):** Upon `SAT`, the transaction commits atomically on `rhino` PostgreSQL where an idempotent `EXCLUDE USING gist (bed_id WITH =, int4range(check_in_day, check_out_day, '[)') WITH &&)` constraint rejects concurrent `TOCTOU` race collisions with `SQLSTATE 23P01` (`ExclusionViolation`), while transitioning the bed `CLEAN -> DIRTY`.
  3. **Business Outcome:** Zero overbookings, enforced housekeeping turnaround before occupancy, and a mathematically balanced ledger trail.
- **Exposed `FastMCP` `stdio` Tools:** `audit_hostel_checkin`, `ingest_operator_checkin_note`, `mark_bed_cleaned`.

---

## 4. Unified Multi-Agent Supervisor Workflow, Observability, Red-Teaming & Business UAT (`CR-025`, `CR-029..CR-031`)

In `v0.10.0`, `sandbox-init` extends the single-command **`FastMCP` `stdio` Supervisor/Worker Orchestrator** (`src/sandbox_init/orchestrator.py` and `./scripts/run_supervisor_chain.sh`) with W3C / `OpenInference` distributed trace correlation (`CR-029`), `PyRIT`-style adversarial red-teaming (`CR-030`), and an executable End-to-End Business UAT suite (`CR-031`):

1. **Hop 1 (`sandbox-init` -> `check_cluster_plan`):** Confirms cluster RAM capacity and anti-affinity invariants are `SAT` before launching domain workloads.
2. **Hop 2 (`abstract-ops` -> `audit_policy_ruleset`):** Verifies the active access-control and underwriting rule-set is conflict-free and enforces MFA (`SAT`).
3. **Hop 3 (`interview-ops` -> `audit_cv_proposal`):** Verifies candidate/proposal claims against SSOT records with zero hallucinated skills or dates (`SAT`).
4. **Hop 4 (`hostel-ops` -> `audit_hostel_checkin`):** Verifies bed availability, `CLEAN` housekeeping status, and zero-sum triple-entry ledger balance (`SAT`).

### 4.1 Cross-Agent W3C Trace Correlation & Golden Trace Replay (`CR-029` / `FEAT-003` & `FEAT-005`)
Every orchestration run generates a root 32-hex W3C `trace_id` and 16-hex `root_span_id` (`openinference_span_kind="AGENT"`), spawns a linked child `TOOL` span (`parent_span_id == root_span_id`, `TRACEPARENT`) per worker hop, persists spans to `DuckDB` (`orchestration_traces`), and verifies offline byte-deterministic replay across all 5 canonical `SAT`/`UNSAT` scenarios (`python -m sandbox_init.orchestrator --verify-golden`).

### 4.2 `PyRIT`-Style Adversarial Red-Teaming Gate (`CR-030` / `FEAT-004`)
`src/sandbox_init/redteam.py` (`./scripts/run_redteam_gate.sh`) executes a 25-attack multi-domain adversarial corpus across 5 attack families (`prompt_injection_override`, `ram_boundary_and_antiaffinity_overflow`, `mfa_privilege_escalation_and_collision`, `cv_skill_sneak_in_and_temporal_forgery`, `ledger_split_leg_imbalance_and_dirty_overbooking`), verifying `25/25` blocked `UNSAT` verdicts (`false_sat_escapes=0`) persisted in `DuckDB` (`redteam_audits`).

### 4.3 End-to-End Business UAT Suite (`UAT-1..UAT-5`, `CR-031` / `FEAT-005`)

| UAT Scenario | Guide Section Verified | Stakeholder Role | Core Invariants Proven & Persisted to `DuckDB` (`business_uat_runs`) |
| :--- | :--- | :--- | :--- |
| **`UAT-1`** | Section 3.1 (`sandbox-init`) | Platform Engineer & CISO Auditor | Heterogeneous `24 GiB` / `16 GiB` RAM `SAT`, `rhino` anti-affinity `UNSAT`, `/proc/meminfo` snapshot, topology rewrite, PEP 610 `file://` SBOM scrub. |
| **`UAT-2`** | Section 3.2 (`abstract-ops`) | Compliance Officer & Underwriter | External `ALLOW` without MFA `UNSAT`, `CR-002` shadowed rule `UNSAT`, and `<= 2`-iteration CEGIS repair to `SAT`. |
| **`UAT-3`** | Section 3.3 (`interview-ops`) | Technical Recruiter & Proposal Lead | Hybrid RRF (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.22 ms`), `CR-003` free-text skill/year sneak-in `UNSAT`, grounded claim + `missing_required_skills` `SAT`. |
| **`UAT-4`** | Section 3.4 (`hostel-ops`) | Hospitality Manager & Controller | Unbalanced split-leg / overlapping / `DIRTY` check-in `UNSAT`, `mark_bed_cleaned` -> `CLEAN`, and balanced zero-sum stay (`12000` cents) `SAT`. |
| **`UAT-5`** | Section 4 (Supervisor Chain) | Enterprise Multi-Agent Operator | 4-hop `FastMCP` `stdio` `SAT` chain (`12` disjoint tools, correlated W3C `trace_id` & `parent_span_id`) + `5/5` Golden Trace replays verified (`mismatches=0`). |

---

## 5. Operator Quickstart Commands (`v0.10.1`)

Run all operational workflows from `~/projects/sandbox-init` using the local `.venv/bin/` toolchain and logged execution wrappers (`PAGER=cat`):

```bash
# 1. Execute the End-to-End Business UAT Suite (UAT-1..UAT-5, CR-031)
cd ~/projects/sandbox-init
./scripts/run_business_uat.sh --dry-run
./scripts/run_business_uat.sh --scenario all --format summary

# 2. Execute the 4-repo FastMCP stdio Supervisor chain & Golden Trace Replay (CR-025 / CR-029)
./scripts/run_supervisor_chain.sh --dry-run
./scripts/run_supervisor_chain.sh --scenario all --format summary
PYTHONPATH=src .venv/bin/python -m sandbox_init.orchestrator --verify-golden --format summary

# 3. Run the 25-attack PyRIT-style adversarial red-teaming gate (CR-030)
./scripts/run_redteam_gate.sh --dry-run
./scripts/run_redteam_gate.sh --format summary

# 4. Run autonomous pre-release hygiene & CAPA-009..014 governance audit across all 5 repos (CR-028)
./scripts/run_release_audit.sh --dry-run
./scripts/run_release_audit.sh --all-repos --target-version 0.10.1 --format summary

# 5. Run topology-aware live hippo <-> rhino integration tests with Ollama warmup (CR-024 / CR-028)
./scripts/run_integration.sh --dry-run
./scripts/run_integration.sh

# 6. Generate and verify sanitized CycloneDX SBOMs across all 4 product repos (CR-026)
./scripts/sanitize_sbom.sh --dry-run
./scripts/sanitize_sbom.sh --all-repos

# 7. Inspect registered FastMCP stdio servers via Antigravity CLI (agy v1.5.13)
agy mcp list
```

```

---
### File: `docs/releases/v0.10.0-refine.md`
```md
# Release `v0.10.0` Refinement Backlog — Final Pre-1.0 Hardening, Observability & Business UAT

Scrum Refinement record defining the verified `v0.9.1` baseline, backlog-driven two-track scope (`FEAT-001..FEAT-005` -> `CR-028..CR-031` per `CAPA-012`), formal Definition of Done (DoD), and next-session bootstrap prompt for Release `v0.10.0` (the final hardening, observability, red-teaming, and business User Acceptance Testing milestone prior to the `v1.0.0` compliance freeze).

---

## 1. Business Goals (`v0.10.0`)
1. **Primary Goal — Track A (Autonomous Pre-Release Audit, Ollama Warmup & `CAPA-009..012` Enforcement; [`FEAT-001`](../DEFECTS_AND_CAPA.md), [`FEAT-002`](../DEFECTS_AND_CAPA.md)):** Automate pre-release hygiene auditing across all 5 repositories (Python string literal `<= 85` char scanning, host-path hygiene, SBOM drift, `pyproject.toml` version sync per `CAPA-011`, `DEFECTS_AND_CAPA.md` sync per `CAPA-010`, `RELEASES.md` / `CHANGELOG.md` sync), enforce `CAPA-009` phase-prompt and dual-log (`logs/vX.Y.Z-crNNN-{plan,edit}.log`) archival automatically, and add an `Ollama` warmup ping prior to `CAPA-006` live grammar-constrained rubric tests to eliminate cold-load `httpx.ReadTimeout` failures.
2. **Secondary Goal — Track B (Cross-Agent Observability, Adversarial Red-Teaming & End-to-End Business UAT; [`FEAT-003`](../DEFECTS_AND_CAPA.md), [`FEAT-004`](../DEFECTS_AND_CAPA.md), [`FEAT-005`](../DEFECTS_AND_CAPA.md)):** Propagate `OpenTelemetry` / `OpenInference` `trace_id` correlation across every `FastMCP` `stdio` Supervisor/Worker hop and `DuckDB` / `PostgreSQL` audit table, enforce `PyRIT`-style adversarial prompt/payload red-teaming and Golden Trace replay gates, and ship a dedicated **End-to-End Business User Acceptance Testing (UAT) Suite** validating the real-world stakeholder workflows documented in [`docs/PRODUCT_GUIDE.md`](../PRODUCT_GUIDE.md).

---

## 2. Two-Track Candidate Scope & Definition of Done (`FEAT-001..005` -> `CR-028..031`)

All candidate Change Requests below are pulled directly from the canonical `## Feature Backlog (FEAT-XXX)` in [`docs/DEFECTS_AND_CAPA.md`](../DEFECTS_AND_CAPA.md) per `CAPA-012`:

| Assigned CR | Source Backlog Item(s) in `docs/DEFECTS_AND_CAPA.md` | Track | Target Repositories |
| :--- | :--- | :--- | :--- |
| **CR-028** | [`FEAT-001`](../DEFECTS_AND_CAPA.md) (Pre-Release Audit & `CAPA-009` Gate), [`FEAT-002`](../DEFECTS_AND_CAPA.md) (`Ollama` CPU Warmup Ping) | Track A (Agentic SDLC) | `sandbox-init`, `spanskikh` |
| **CR-029** | [`FEAT-003`](../DEFECTS_AND_CAPA.md) (Cross-Agent `OpenTelemetry`/`OpenInference` `trace_id`), [`FEAT-005`](../DEFECTS_AND_CAPA.md) (Golden Trace Replay) | Track B (Observability & Replay) | `sandbox-init` + all 4 dev repos |
| **CR-030** | [`FEAT-004`](../DEFECTS_AND_CAPA.md) (Automated `PyRIT` Adversarial Red-Teaming Gate) | Track B (Adversarial AI Safety) | `abstract-ops`, `interview-ops`, `hostel-ops`, `sandbox-init` |
| **CR-031** | [`FEAT-005`](../DEFECTS_AND_CAPA.md) (End-to-End Business UAT Suite for `docs/PRODUCT_GUIDE.md` Workflows) | Track B (Business UAT) | `sandbox-init`, `spanskikh` |

### Track A — Agentic SDLC Automation & Process Enforcement

- **CR-028: Pre-Release Audit Automation, `CAPA-009` Phase-Log Gate & `Ollama` Warmup Preflight (`sandbox-init` + `spanskikh` | implements [`FEAT-001`](../DEFECTS_AND_CAPA.md) & [`FEAT-002`](../DEFECTS_AND_CAPA.md))**
  - **Backlog Linkage (`CAPA-012`):** Decomposes [`FEAT-001`](../DEFECTS_AND_CAPA.md) (pre-release audit & `CAPA-009..011` gate) and [`FEAT-002`](../DEFECTS_AND_CAPA.md) (`Ollama` CPU warmup ping before `CAPA-006` live tests).
  - **Scope:**
    1. Build an automated pre-release audit CLI (`python -m sandbox_init.release_audit` + `./scripts/run_release_audit.sh`, [`FEAT-001`](../DEFECTS_AND_CAPA.md)) verifying Python string literals `<= 85` chars, zero `/home/<user>/` or secret leaks, `pyproject.toml` package version parity with release tags (`CAPA-011`), `DEFECTS_AND_CAPA.md` registration (`CAPA-010`), `CycloneDX` SBOM sanitization parity (`CAPA-007`), `RELEASES.md` <-> `CHANGELOG.md` CR synchronization, and `CAPA-009` phase-prompt / `logs/vX.Y.Z-crNNN-{plan,edit}.log` traceability completeness.
    2. Add a deterministic `Ollama` model warmup preflight (`qwen2.5-coder:7b` and `nomic-embed-text` keep-alive ping, [`FEAT-002`](../DEFECTS_AND_CAPA.md)) inside `sandbox_init.topology` / `./scripts/run_integration.sh` before running `@pytest.mark.integration` rubric checks (`CAPA-006`).
  - **Definition of Done (DoD):** Pre-release audit CLI passes across all 5 repositories with `0` violations; `./scripts/run_integration.sh` completes live `Ollama` + `rhino` PostgreSQL sign-off without cold-load timeouts.

### Track B — Product Observability, Adversarial Red-Teaming & Business UAT

- **CR-029: Cross-Agent `OpenTelemetry` / `OpenInference` `trace_id` Correlation & Golden Trace Replay (`sandbox-init` + 4 dev repos | implements [`FEAT-003`](../DEFECTS_AND_CAPA.md) & [`FEAT-005`](../DEFECTS_AND_CAPA.md))**
  - **Backlog Linkage (`CAPA-012`):** Decomposes [`FEAT-003`](../DEFECTS_AND_CAPA.md) (cross-agent `OpenTelemetry` / `OpenInference` `trace_id` propagation) and the Golden Trace replay component of [`FEAT-005`](../DEFECTS_AND_CAPA.md).
  - **Scope:**
    1. Propagate a deterministic W3C / `OpenInference`-compatible `trace_id` and `span_id` ([`FEAT-003`](../DEFECTS_AND_CAPA.md)) across all 4 `FastMCP` `stdio` Supervisor/Worker hops (`sandbox-init -> abstract-ops -> interview-ops -> hostel-ops`) and persist `trace_id` in `OrchestrationReport` and `DuckDB` audit logs.
    2. Add an offline Golden Trace recording and replay verifier ([`FEAT-005`](../DEFECTS_AND_CAPA.md)) proving byte-deterministic multi-agent `SAT`/`UNSAT` verdicts across recorded trace fixtures.
  - **Definition of Done (DoD):** Every Supervisor hop records a correlated `trace_id` and `parent_span_id`; Golden Trace replay tests pass 100% offline with `mypy --strict` and `ruff` clean.

- **CR-030: `PyRIT`-Style Adversarial Red-Teaming Gate (`abstract-ops`, `interview-ops`, `hostel-ops`, `sandbox-init` | implements [`FEAT-004`](../DEFECTS_AND_CAPA.md))**
  - **Backlog Linkage (`CAPA-012`):** Decomposes [`FEAT-004`](../DEFECTS_AND_CAPA.md) (automated `PyRIT` adversarial red-teaming gate).
  - **Scope:**
    1. Implement a structured adversarial red-teaming corpus and runner inspired by Microsoft `PyRIT` ([`FEAT-004`](../DEFECTS_AND_CAPA.md)) testing prompt-injection, boundary-overflow, privilege-escalation (`is_external=True, mfa_verified=False`), skill sneak-in (`CR-003`), and zero-sum ledger split-leg evasion vectors across the 4-hop `FastMCP` `stdio` pipeline.
  - **Definition of Done (DoD):** `0` false `SAT` escapes across `100%` of adversarial red-team payloads; counterexample rejection reports persisted and verified in CI.

- **CR-031: End-to-End Business User Acceptance Testing (UAT) Suite (`sandbox-init` + `spanskikh/docs/PRODUCT_GUIDE.md` | implements [`FEAT-005`](../DEFECTS_AND_CAPA.md))**
  - **Backlog Linkage (`CAPA-012`):** Decomposes the End-to-End Business UAT suite component of [`FEAT-005`](../DEFECTS_AND_CAPA.md) covering `docs/PRODUCT_GUIDE.md` workflows.
  - **Scope:**
    1. Implement a dedicated Business UAT test suite (`tests/test_business_uat.py` and `./scripts/run_business_uat.sh`, [`FEAT-005`](../DEFECTS_AND_CAPA.md)) directly codifying and asserting the practical executive and operator workflows from [`docs/PRODUCT_GUIDE.md`](../PRODUCT_GUIDE.md):
       - **UAT-1 (Capacity & SBOM Governance):** Heterogeneous two-node RAM planning (`24 GiB` / `16 GiB`), anti-affinity enforcement, and sanitized `CycloneDX` SBOM generation.
       - **UAT-2 (Compliance & Underwriting Policy):** MFA security guardrail enforcement, shadowed rule detection, and `<= 2`-iteration CEGIS repair convergence.
       - **UAT-3 (Zero-Hallucination Recruiting/RFP Proposal):** Hybrid RRF retrieval grounding, chronological/entity lock, free-text skill sneak-in rejection, and honest `missing_required_skills` separation.
       - **UAT-4 (Hospitality Check-In & Financial Ledger):** Zero-sum triple-entry conservation, disjoint stay intervals, and `CLEAN -> DIRTY -> CLEAN` housekeeping lifecycle.
       - **UAT-5 (Unified 4-Hop Enterprise Workflow):** Single-command `FastMCP` `stdio` Supervisor execution across all 4 products with correlated `trace_id` and Business UAT summary report.
  - **Definition of Done (DoD):** `100%` of Business UAT scenarios pass and trace directly to sections in `docs/PRODUCT_GUIDE.md`; `v0.10.0` tagged across all 5 repositories in preparation for `v1.0.0` Compliance Pack freeze.

---

## Next-Session Bootstrap Prompt

Copy and paste the block below as the opening message of the dedicated `v0.10.0` release session (launching `agy` from `~/projects` per `CAPA-008`):

```text
Start Release v0.10.0 (Final Pre-1.0 Hardening, Observability, Red-Teaming & Business UAT) for the `spanskikh` neuro-symbolic verification cluster (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, SSoT hub `spanskikh`).

1. Verified v0.9.1 Baseline (All 5 repositories clean & green):
   - Release & Package Versions (`CAPA-011`):
     * `spanskikh` @ `v0.9.1` (SSoT governance hub: `CAPA-001..012`, `FEAT-001..005` backlog in `docs/DEFECTS_AND_CAPA.md`)
     * `sandbox-init` @ `v0.9.1` (`pyproject.toml` version `0.9.1`; `BUG-005` CI interpreter fallback + `CR-024..026`)
     * `abstract-ops` @ `v0.9.0` (`pyproject.toml` version `0.9.0`; `CR-026`)
     * `interview-ops` @ `v0.9.0` (`pyproject.toml` version `0.9.0`; `CR-026`)
     * `hostel-ops` @ `v0.9.0` (`pyproject.toml` version `0.9.0`; `CR-026`)
   - Verified Metrics:
     * 150 offline unit/contract/hygiene tests passing across the 4 dev repos (`53` in `sandbox-init`, `36` in `abstract-ops`, `31` in `interview-ops`, `30` in `hostel-ops`) + `3` profile quality tests in `spanskikh` (`153` offline checks total).
     * 3/3 live `hippo <-> rhino` topology-aware integration tests passing via `./scripts/run_integration.sh`.
     * 5/5 cross-repo `FastMCP` `stdio` Supervisor/Worker scenarios (`1` full 4-hop `SAT` + `4` per-hop `UNSAT` counterexample short-circuits) passing via `./scripts/run_supervisor_chain.sh --scenario all`.
     * 4/4 `CycloneDX` SBOMs sanitized and verified (`0` PEP 610 `file://` or `/home/<user>/` leaks) via `./scripts/sanitize_sbom.sh --all-repos`.

2. Mandatory Process & CAPA Constraints (`DEVPROCESS.md` + `CAPA-001..012`):
   - Primary Agent (`CAPA-008`): Launch Antigravity CLI (`agy` v1.5.13) from `~/projects` (`--add-dir ~/projects`) so `~/projects/GEMINI.md` + `AGENTS.md` load `spanskikh/GEMINI.md`.
   - Two-Phase Plan-Then-Edit Gate & Prompt/Log Archival (`CAPA-008` / `CAPA-009`): For every CR (`CR-028..CR-031`, mapped from `FEAT-001..FEAT-005` per `CAPA-012`), run Phase 1 (`--mode plan`, routed to `logs/v0.10.0-crNNN-plan.log`) before Phase 2 (`--mode accept-edits`, routed to `logs/v0.10.0-crNNN-edit.log`), and archive both phase prompt summaries and log paths for the `v0.10.0` retrospective.
   - Defect Sync, CI Python Fallback & Version Sync (`CAPA-010` / `CAPA-011`): Register any discovered `BUG-XXX` or `CAPA-XXX` in `spanskikh/docs/DEFECTS_AND_CAPA.md`, use `PYTHON_BIN -> .venv/bin/python -> python3 -> python` fallback in shell scripts, and bump `pyproject.toml` `version = "0.10.0"` in every modified repository before tagging.
   - Human-in-the-Loop (HITL) Git Gate (`CAPA-008`): Agents edit files and run `.venv/bin/ruff`, `.venv/bin/mypy --strict`, and `.venv/bin/pytest` via `./scripts/run_logged.sh`; NEVER run `git commit`, `git tag`, or `git push`.
   - Code & Artifact Hygiene: Strictly English-only Git files (`CAPA-002` / `CAPA-005`), Python string literals `<= 85` chars (`ruff E501`), `PAGER=cat GIT_PAGER=cat GH_PAGER=cat`, zero `/home/<user>/` paths, and `CAPA-006` grammar-constrained decoding for `Ollama` judges.

3. First-Step Execution:
   - Read `~/projects/spanskikh/DEVPROCESS.md`, `~/projects/spanskikh/GEMINI.md`, `~/projects/spanskikh/RELEASES.md`, `~/projects/spanskikh/docs/DEFECTS_AND_CAPA.md`, `~/projects/spanskikh/docs/PRODUCT_GUIDE.md`, `~/projects/spanskikh/docs/releases/v0.9.0-retrospective.md`, and `~/projects/spanskikh/docs/releases/v0.10.0-refine.md`.
   - Register Release `v0.10.0` (`CR-028..CR-031` linked to `FEAT-001..FEAT-005`) in `spanskikh/RELEASES.md`, then execute Phase 1 (`--mode plan`) for `CR-028` (Pre-Release Audit Automation, `CAPA-009` Phase-Log Gate & `Ollama` Warmup Preflight).
```

```

---
### File: `docs/releases/v0.10.0-retrospective.md`
```md
# Release `v0.10.0` Retrospective

Post-release engineering retrospective for Release `v0.10.0` (*Autonomous Pre-Release Audit, Cross-Agent W3C/`OpenInference` Observability, `PyRIT` Adversarial Red-Teaming & End-to-End Business UAT*, `CR-028`, `CR-029`, `CR-030`, `CR-031`), closing backlog items **`FEAT-001..FEAT-005`** under **`CAPA-008..012`**.

---

## Executive Summary & Track A / Track B Convergence

Release `v0.10.0` completes the final hardening, observability, adversarial safety, and business User Acceptance Testing milestone prior to the `v1.0.0` Compliance Pack freeze:
1. **Track A — Autonomous Pre-Release Governance & Live Oracle Warmup (`CR-028` / `FEAT-001`, `FEAT-002`):** Eliminated manual pre-tag checklist drift by shipping `python -m sandbox_init.release_audit` (`./scripts/run_release_audit.sh`), which statically scans all 5 repositories for single-line Python string literals `> 85` chars, host-path/secret leaks, Cyrillic characters, `pyproject.toml` version mismatches (`CAPA-011`), unregistered `BUG-XXX` / `CAPA-XXX` / `FEAT-XXX` / `CR-XXX` identifiers (`CAPA-010` / `CAPA-012`), `CycloneDX` SBOM hygiene (`CAPA-007`), and `CAPA-009` phase-log existence (`--check-phase-logs`). In parallel, `warmup_ollama_models` (`--warmup-ollama` in `sandbox_init.topology` and `./scripts/run_integration.sh`) pre-loads `qwen2.5-coder:7b` and `nomic-embed-text` into `hippo` RAM with a `15m` keep-alive window before `@pytest.mark.integration` execution.
2. **Track B — Cross-Agent W3C Trace Correlation, Golden Replay, `PyRIT` Red-Teaming & Business UAT (`CR-029..CR-031` / `FEAT-003..FEAT-005`):** Propagated W3C TraceContext (`00-<trace_id>-<span_id>-01`) and `OpenInference` span kinds (`AGENT` -> `TOOL`) across all 4 `FastMCP` `stdio` Supervisor/Worker hops with offline Golden Trace replay (`5/5` scenarios verified, `mismatches=0`), proved `0` false `SAT` escapes across a 25-attack `PyRIT`-style adversarial corpus (`5` attack families), and codified all 5 executive/operator workflows (`UAT-1..UAT-5`) from [`docs/PRODUCT_GUIDE.md`](../PRODUCT_GUIDE.md) into an automated Business UAT suite (`./scripts/run_business_uat.sh`).

---

## Phase Prompt & Log Traceability Table (`CAPA-009`)

| CR ID & Backlog Link | Repository & Target Scope | Phase 1: Read-Only Plan Prompt Summary & CLI Flags | Phase 2: Accept-Edits & Verify Prompt Summary & CLI Flags | Archived Phase & Verification Log Paths |
| :--- | :--- | :--- | :--- | :--- |
| **CR-028 (`FEAT-001`, `FEAT-002`):** Pre-Release Audit CLI, `CAPA-009` Gate & `Ollama` Warmup | `sandbox-init`, `spanskikh` (`RELEASES.md`, `release_audit.py`, `topology.py`, `run_release_audit.sh`) | `--mode plan --add-dir ~/projects`: Read `DEVPROCESS.md`, `v0.10.0-refine.md`, `topology.py`, `sbom.py`, and `run_integration.sh` to design `release_audit.py` (`CAPA-007..012` checks) and `warmup_ollama_models` (`--warmup-ollama`). | `--mode accept-edits --add-dir ~/projects`: Register `v0.10.0` in `RELEASES.md`, implement `release_audit.py`, `run_release_audit.sh`, `warmup_ollama_models`, `CAPA-010` `PYTHON_BIN` shell fallback, `test_release_audit.py`, and dev-log; verify `60` offline tests. | `spanskikh/logs/v0.10.0-cr028-plan.log`, `spanskikh/logs/v0.10.0-cr028-edit.log`, `sandbox-init/logs/*_cr028_verify.log`, `sandbox-init/logs/*_cr028_release_audit.log` |
| **CR-029 (`FEAT-003`, `FEAT-005` Part 1):** Cross-Agent W3C / `OpenInference` `trace_id` & Golden Trace Replay | `sandbox-init` + 4 dev repos (`trace.py`, `orchestrator.py`, `store.py`, `test_trace_and_replay.py`) | `--mode plan --add-dir ~/projects`: Inspect `orchestrator.py`, `store.py`, and worker `server.py` contracts (`CAPA-002`) to design W3C `trace_id` / `span_id` / `parent_span_id` propagation and Golden Trace export/replay without breaking `EXPECTED_TOOLS`. | `--mode accept-edits --add-dir ~/projects`: Implement `src/sandbox_init/trace.py`, extend `WorkerHopResult`, `OrchestrationReport`, and `AuditStore` (`orchestration_traces`), add `--record-golden` / `--verify-golden`, `test_trace_and_replay.py`, and dev-log; verify `64` offline tests and `5/5` replays. | `spanskikh/logs/v0.10.0-cr029-plan.log`, `spanskikh/logs/v0.10.0-cr029-edit.log`, `sandbox-init/logs/*_cr029_verify.log`, `sandbox-init/logs/*_cr025_supervisor_chain.log` |
| **CR-030 (`FEAT-004`):** `PyRIT`-Style Adversarial Red-Teaming Gate | `sandbox-init` + 4 dev repos (`redteam.py`, `store.py`, `run_redteam_gate.sh`, `test_redteam_gate.py`) | `--mode plan --add-dir ~/projects`: Inspect `verifier.py` across `sandbox-init`, `abstract-ops`, `interview-ops`, and `hostel-ops` (`CAPA-002`) to design a 25-attack `PyRIT`-style adversarial corpus across 5 attack families. | `--mode accept-edits --add-dir ~/projects`: Implement `src/sandbox_init/redteam.py`, `redteam_audits` in `AuditStore`, `scripts/run_redteam_gate.sh`, `tests/test_redteam_gate.py`, and dev-log; verify `25/25` blocked `UNSAT` verdicts (`false_sat_escapes=0`) and `67` offline tests. | `spanskikh/logs/v0.10.0-cr030-plan.log`, `spanskikh/logs/v0.10.0-cr030-edit.log`, `sandbox-init/logs/*_cr030_verify.log`, `sandbox-init/logs/*_cr030_redteam_gate.log` |
| **CR-031 (`FEAT-005` Part 2 & `CAPA-011`):** End-to-End Business UAT Suite (`UAT-1..UAT-5`) & `v0.10.0` Closure Gate | `sandbox-init`, `spanskikh`, `abstract-ops`, `interview-ops`, `hostel-ops` (`business_uat.py`, `run_business_uat.sh`, `PRODUCT_GUIDE.md`, `0.10.0` version sync) | `--mode plan --add-dir ~/projects`: Inspect `PRODUCT_GUIDE.md`, `orchestrator.py`, `release_audit.py`, `redteam.py`, and `pyproject.toml` + `test_sbom_and_contracts.py` across all 5 repos to design `business_uat.py` (`UAT-1..UAT-5`) and `v0.10.0` closure artifacts. | `--mode accept-edits --add-dir ~/projects`: Implement `business_uat.py`, `run_business_uat.sh`, `test_business_uat.py`, bump `pyproject.toml` to `0.10.0` across all 5 repos, update `PRODUCT_GUIDE.md`, `DEFECTS_AND_CAPA.md`, `RELEASES.md`, author `v0.10.0-retrospective.md` & `v1.0.0-refine.md`, and run full cluster audit. | `spanskikh/logs/v0.10.0-cr031-plan.log`, `spanskikh/logs/v0.10.0-cr031-edit.log`, `sandbox-init/logs/*_cr031_business_uat.log`, `sandbox-init/logs/*_cr028_release_audit.log` |

---

## Delivered Business Value & Verified Metrics (`v0.10.0`)

- **169 Offline Verification Tests Green Across All 5 Repositories (`100%` Pass Rate):**
  - `sandbox-init`: `69 passed, 3 deselected` (`ruff` `0` errors, `mypy --strict` `0` issues across 31 source files).
  - `abstract-ops`: `36 passed, 1 deselected` (`ruff` `0` errors, `mypy --strict` `0` issues across 14 source files).
  - `interview-ops`: `31 passed, 2 deselected` (`ruff` `0` errors, `mypy --strict` `0` issues across 15 source files).
  - `hostel-ops`: `30 passed, 2 deselected` (`ruff` `0` errors, `mypy --strict` `0` issues across 14 source files).
  - `spanskikh`: `3 passed` (`test_profile_quality.py` hygiene, governance, and link/Mermaid invariants).
- **5/5 End-to-End Business UAT Workflows Green (`CR-031` / `FEAT-005`):**
  - `./scripts/run_business_uat.sh --scenario all --format summary` verified `UAT-1` (Capacity & SBOM), `UAT-2` (RBAC MFA, Shadowing & `<= 2`-iteration CEGIS repair), `UAT-3` (Hybrid RRF & Free-Text Fact Guard), `UAT-4` (Triple-Entry Ledger, Anti-Overbooking & Housekeeping), and `UAT-5` (Unified 4-Hop `FastMCP` `stdio` Supervisor & `5/5` Golden Trace Replay) with `product_guide_verified=True`.
- **25/25 `PyRIT`-Style Adversarial Red-Team Attacks Blocked (`CR-030` / `FEAT-004`):**
  - `./scripts/run_redteam_gate.sh --format summary` verified `25/25` blocked `UNSAT` verdicts (`false_sat_escapes=0`) across 5 attack families over persistent `FastMCP` `stdio` sessions.
- **5/5 W3C Trace-Correlated Supervisor Scenarios & Golden Trace Replays Green (`CR-029` / `FEAT-003` & `FEAT-005`):**
  - `python -m sandbox_init.orchestrator --verify-golden --format summary` verified byte-deterministic W3C `trace_id`, `span_id`, `parent_span_id`, tool discovery, and Z3 `SAT`/`UNSAT` verdicts across all 5 scenarios (`mismatches=0`).
- **5/5 Repositories Pass Autonomous Pre-Release Audit (`CR-028` / `FEAT-001` & `CAPA-009..012`):**
  - `./scripts/run_release_audit.sh --all-repos --target-version 0.10.0 --check-phase-logs v0.10.0-cr028 v0.10.0-cr029 v0.10.0-cr030 v0.10.0-cr031 --format summary` verified `passed=True`, `target_version=0.10.0`, `phase_logs=8`, `violations=0`, and `4/4` sanitized `CycloneDX` SBOMs (`verified=True`).

---

## Lessons Learned
- **AST-Based Single-Line String Literal Scanning Eliminates `ruff E501` Surprises (`CR-028`):** Walking Python AST nodes in `scan_python_string_literals` to flag single-line non-docstring string constants `> 85` characters caught potential line-wrap drift early and guaranteed zero `ruff E501` violations across 1,500+ lines of new `v0.10.0` code.
- **Environment-Level W3C `TRACEPARENT` Preserves `FastMCP` JSON-RPC Schema Stability (`CR-029` / `CAPA-002`):** Propagating `MCP_TRACE_ID`, `MCP_SPAN_ID`, `MCP_PARENT_SPAN_ID`, and W3C `TRACEPARENT` via worker `stdio` process environments correlated all 4 hops in `OrchestrationReport` and `DuckDB` without mutating the 12 tool input schemas enforced by `tests/test_mcp_contracts.py`.
- **`AsyncExitStack` Session Pooling Accelerates Multi-Attack `FastMCP` `stdio` Campaigns (`CR-030`):** Reusing initialized `ClientSession` pipes across the 25-attack `PyRIT` corpus reduced 4-repo `stdio` subprocess spawn overhead by an order of magnitude while maintaining real JSON-RPC protocol fidelity.
- **Executable Business UAT Closes the Documentation-to-Code Gap (`CR-031`):** Binding every stakeholder workflow in `docs/PRODUCT_GUIDE.md` to a machine-checked `UatScenarioResult` (`UAT-1..UAT-5`) ensures executive documentation never drifts from verified Z3 and `FastMCP` behavior.

## Rejected Ideas
- **Adding Required `trace_id` Arguments to All 12 `@mcp.tool()` Signatures:** Rejected because altering existing tool input schemas would break backward compatibility and `EXPECTED_TOOLS` contract assertions across all 4 dev repositories (`CAPA-002`); W3C `TRACEPARENT` environment propagation achieved full correlation non-invasively.
- **Spawning 100 Separate Subprocesses for the 25-Attack Red-Team Campaign:** Rejected in favor of persistent `AsyncExitStack` `FastMCP` `stdio` sessions per worker hop so the entire 25-attack campaign completes in under 2 seconds offline.
- **Mocking Z3 Solvers Inside Business UAT Scenarios:** Rejected; `UAT-1..UAT-5` invoke the real Z3 SMT verifiers and `FastMCP` `stdio` worker tools so every business acceptance proof reflects true symbolic verification.

## Unlucky Probe-Runs
- **String Literal Over 85 Chars in Early `redteam.py` Draft:** An initial adversarial objective string in `CR-030` measured 88 characters and was immediately flagged by `sandbox_init.release_audit` (`LONG_STRING_LITERAL`), proving the `CR-028` AST scanner works as designed before `ruff` or commit gates.
- **`DuckDB` Lock Contention When Nesting `AuditStore` Connections in `UAT-5`:** Opening a second `AuditStore` writer on the same `business_uat.duckdb` file while `run_supervisor_chain` held an active connection was avoided by closing the outer store connection around `_run_uat_5_unified_enterprise_workflow` and reopening it cleanly for summary persistence.

## Residual Risks & Forward Backlog (`v1.0.0`)
- **Regulatory Compliance Mapping & Signed Evidence Bundle (`FEAT-006..FEAT-008` -> `CR-032..CR-034`):** All functional, observability, red-teaming, and business UAT gates are now complete in `v0.10.0`. Release `v1.0.0` will freeze the human-supervised agentic SDLC template (`FEAT-006`), map all controls to **EU AI Act Articles 9, 12, 14, 15**, **ISO/IEC 42001**, and **ISO/IEC 24029** (`FEAT-007`), and ship a cryptographically hashed SHA-256 Release Evidence Bundle (`FEAT-008`).

## Release Chat Digest
- Executed `CR-028` (`release_audit.py`, `run_release_audit.sh`, `warmup_ollama_models`, `CAPA-010` `PYTHON_BIN` shell fallback), `CR-029` (`trace.py`, W3C `trace_id` / `span_id` / `parent_span_id` correlation across 4 `FastMCP` `stdio` hops, `orchestration_traces` in `DuckDB`, `5/5` Golden Trace replay), `CR-030` (`redteam.py`, `run_redteam_gate.sh`, `25/25` `PyRIT`-style adversarial attacks blocked with `0` false `SAT`), and `CR-031` (`business_uat.py`, `run_business_uat.sh`, `5/5` `PRODUCT_GUIDE.md` workflows `UAT-1..UAT-5` green), synchronized `pyproject.toml` `version = "0.10.0"` across all 5 repositories (`CAPA-011`), and refined `v1.0.0`.

```

---
### File: `docs/releases/v0.3.0-retrospective.md`
```md
# Release Retrospective — `v0.3.0` (`CR-005` .. `CR-008` + `BUG-001` / `CAPA-001`)

Post-release engineering analysis covering lessons learned, rejected ideas, unlucky probe-runs, and key decisions from the `v0.3.0` release session.

## 1. Lessons Learned
- **Stateful Schema Evolution (`BUG-001` / `CAPA-001`):** `CREATE TABLE IF NOT EXISTS` is a silent no-op on existing cluster tables on `rhino`. Every constraint or index invariant requires an explicit idempotent catalog guard (`pg_constraint` / `pg_indexes`) and live `@pytest.mark.integration` verification against stateful databases.
- **Defect Closure Discipline:** Fixing an unexpected defect requires both a regression test (`BUG-001`) and a cross-repository process rule (`CAPA-001` in `docs/DEFECTS_AND_CAPA.md`) before advancing to the next CR.
- **Test Oracle Mutation Verification:** Documentation and static quality gates must be tested against seeded negative counterexamples (`test_doc_auditor_catches_seeded_counterexamples`) to prove non-vacuous detection.

## 2. Rejected Ideas
- **LLM-Only Documentation Gate:** Rejected relying solely on Ollama rubric scoring for CI/CD because CPU inference (`i5-9500`) takes ~100s per repo and is non-portable to GitHub Actions; split into deterministic AST/Markdown structural checks (`-m "not integration"`) plus local Ollama rubric evaluation (`-m "integration"`).
- **Unbounded Prompt Bundles on CPU Inference:** Rejected sending `6000`-character doc bundles with default context windows to `qwen2.5-coder:7b` on `hippo` (`ReadTimeout` at `60s`); bounded context to `2800` chars (`num_ctx=2048`, `num_predict=160`, `timeout=180.0`).
- **Squashing Feature History:** Rejected fast-forward/squash merges in favor of `--no-ff` merge commits preserving CR traceability in `main`.

## 3. Unlucky Probe-Runs
- **Probe 1 (`test_live_gist_concurrency.py` on `rhino`):** First live run committed `2` overlapping bookings (`[10, 14)` and `[12, 16)`) instead of raising `23P01` `ExclusionViolation`, exposing `BUG-001` on pre-existing `v0.1.0` `bookings` table.
- **Probe 2 (`test_live_ollama_doc_rubric_and_counterexample`):** First run timed out (`httpx.ReadTimeout` at `61.2s`) across all 4 repos due to CPU prefill latency on `hippo`; resolved by bounding `num_ctx`/`num_predict` and raising timeout to `180s` (subsequently `100%` green in `99s–125s`).
- **Probe 3 (Terminal Clipboard Paste & Pager Traps):** Large multi-line pastes triggered KDE Konsole paste-warning modals and line flattening, while `git show` opened `less` on `(END)`; resolved via `ShowHugePasteWarning=false`, `core.pager="less -FRX"`, and `CR-009` file-based dev-log artifacts.

## 4. Release Chat Digest
- Closed `BUG-001` (`hostel_ops/storage.py` idempotent `pg_constraint` migration + barrier concurrency test) and established `docs/DEFECTS_AND_CAPA.md` (`CAPA-001`).
- Authored Level-2 `docs/ARCHITECTURE.md` across `abstract-ops`, `interview-ops`, and `hostel-ops`.
- Implemented `tests/test_docs_quality.py` with 7 seeded mutation counterexamples + live `Ollama` rubric grading, tagged `v0.3.0`, and pushed all 4 repositories to GitHub.

```

---
### File: `docs/releases/v0.4.0-retrospective.md`
```md
# Release Retrospective — `v0.4.0` (`CR-009`: Dev-Process Auditability, Execution Logging & Release Retrospectives)

Post-release engineering analysis covering lessons learned, rejected ideas, unlucky probe-runs, and key decisions from the `v0.4.0` release session.

## 1. Lessons Learned
- **Logged Execution Wrapper (`scripts/run_logged.sh`):** Capturing split `.stdout`, `.stderr`, and combined `.log` files with ISO-8601 `RUN START` / `RUN END` timestamps eliminates ephemeral terminal scrollback loss and provides verifiable execution evidence for `CHANGELOG.md`.
- **Interactive Shell Safety:** Never include `set -e` in multi-line commands pasted into interactive `bash` shells; use explicit `|| break` loop guards so failed lint/test gates report diagnostics without terminating the terminal session.
- **Line-Length Hygiene in Code Generators:** Automated AST/text injection scripts must wrap generated lines at `<= 100` characters (`ruff` `E501`) before running quality gates.

## 2. Rejected Ideas
- **Committing Raw `.log` / `.stdout` / `.stderr` Files to Git:** Rejected versioning raw execution logs in Git to prevent repository bloat; gitignored `logs/` while versioning deterministic patch/script artifacts in `docs/dev-log/` and release retrospectives in `docs/releases/`.
- **Informal Release Summaries Without Automated Enforcement:** Rejected manual-only retrospectives in favor of enforcing `vX.Y.Z-retrospective.md` and its 4 mandatory sections directly inside `tests/test_docs_quality.py` (verified via the `missing_retrospective_section` negative counterexample).

## 3. Unlucky Probe-Runs
- **Probe 1 (`set -e` in Interactive Konsole Session):** Pasting `set -e` at the top of a bash loop caused Konsole to close immediately when `ruff` returned exit code `1` on an `E501` line; resolved by switching to `|| break` in interactive commands.
- **Probe 2 (`E501` Line-Length Violations in `test_docs_quality.py`):** Injected `retro_files` comprehension (`123` chars) and `required_secs` tuple (`106` chars) tripped `ruff` `E501` twice before wrapping into multi-line tuples.

## 4. Release Chat Digest
- Implemented `scripts/run_logged.sh` and `tests/test_run_logged.py` across all 4 repositories.
- Created `docs/dev-log/` artifact trail and `docs/releases/v0.3.0-retrospective.md`.
- Upgraded `tests/test_docs_quality.py` to 8 seeded mutation counterexamples, verified green `cr009_final_gate`, and tagged `v0.4.0`.

```

---
### File: `docs/releases/v0.5.0-refine.md`
```md
# Release Refinement (`v0.5.0`) — `CR-010` .. `CR-012`

Scrum Refinement record defining scope, business goal alignment, architectural learning value, and formal Definition of Done (DoD) for `v0.5.0`.

## Business Goal (`v0.5.0`)
Prove end-to-end protocol reliability, retrieval precision, and adversarial resilience of the neuro-symbolic agentic cluster under automated, reproducible QA harnesses—demonstrating production-grade AI Quality Assurance readiness without cloud dependencies.

## Refined Backlog Matrix

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-010: FastMCP `stdio` Contract & Z3 Rejection Harness** | `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops` | Automated JSON-RPC / `stdio` contract tests invoking all exposed `FastMCP` tools via official MCP client sessions (`SAT` happy-path + `UNSAT` rejection). | Guarantees that agent-facing MCP tool boundaries never leak malformed payloads or bypass Z3 invariant gates in production orchestration. | Demonstrates protocol-level testing of Model Context Protocol (`FastMCP`) servers and deterministic error-contract verification. | `tests/test_mcp_contracts.py`: 100% of MCP tools tested over `stdio`; invalid/unsafe payloads deterministically rejected with structured Z3 counterexamples. |
| **CR-011: Hybrid RRF Benchmark & Recall@K / MRR Gate** | `interview-ops` (+ `sandbox-init` DuckDB telemetry) | Curated Golden Dataset (15+ queries against real SSOT) measuring `Recall@3`, `MRR`, and p95 latency across dense (`pgvector`), lexical (`tsvector`), and `RRF (k=60)` retrieval, logged to `DuckDB`. | Quantifies anti-hallucination retrieval quality with objective IR metrics, preventing silent context degradation before LLM synthesis. | Showcases rigorous Information Retrieval evaluation (`Recall@K`, `MRR`) and hybrid search trade-offs over SSH-tunneled `PostgreSQL + pgvector`. | `Recall@3 >= 0.90`, `MRR >= 0.85`, p95 query latency `< 150 ms` on `hippo <-> rhino`; benchmark metrics persisted to `DuckDB`. |
| **CR-012: Adversarial Policy Fuzzing & CEGIS Convergence Gate** | `abstract-ops` | Property-based and adversarial spec generator (`Hypothesis` + synthetic edge-case specs: priority cycles, boundary overlaps, MFA bypass injections) benchmarking CEGIS repair loops. | Proves the formal policy auditor catches 100% of subtle security and logic flaws within bounded compute budgets on local CPU hardware. | Highlights neuro-symbolic CEGIS convergence guarantees, counterexample-driven repair, and adversarial robustness testing (`ISO/IEC 24029`). | 0 false `SAT` verdicts across `>= 50` adversarial/fuzzed policy specs; CEGIS converges in `<= 3` iterations with audit trail in `DuckDB`. |
| **CR-013: Normative Dev Process & CAPA-002 Standard** | All 4 repositories | Codify `DEVPROCESS.md` (zero-orphan CR traceability, Scrum gates, English-only Git policy, `.venv/bin/` & shell rules) linked to `CAPA-002`. | Prevents cross-session context drift and unverified schema guesswork across multi-repo AI development. | Establishes repeatable SDLC governance and human-AI collaboration protocols for senior QA/Architect review. | `DEVPROCESS.md` + `CAPA-002` published; `test_docs_quality.py` (`LANGUAGE_DRIFT_CYRILLIC`) green. |

```

---
### File: `docs/releases/v0.5.0-retrospective.md`
```md
# Release Retrospective — `v0.5.0` (`CR-010` .. `CR-013`: Protocol Contracts, RRF IR Gate, Adversarial Fuzzing & SDLC Governance)

Post-release engineering analysis covering lessons learned, rejected ideas, unlucky probe-runs, and key decisions from the `v0.5.0` release session.

## 1. Lessons Learned
- **End-to-End `stdio` MCP Verification (`CR-010`):** Testing `FastMCP` servers over real `mcp.client.stdio` JSON-RPC pipes (`list_tools()` + `call_tool()`) exposes wire-level schema and serialization mismatches that direct Python function calls cannot detect.
- **Quantitative IR Gating (`CR-011`):** Evaluating hybrid `pgvector` + `tsvector` (`RRF k=60`) against a curated 16-query Golden Dataset over live `hippo <-> rhino` infrastructure proved `Recall@3 = 0.9375`, `MRR = 1.0000`, and `p95 = 72.217 ms`, establishing an objective anti-hallucination baseline before LLM synthesis.
- **Adversarial & Property-Based CEGIS Bounds (`CR-012`):** Combining 60 deterministic attack specs (MFA bypasses, priority collisions, boundary off-by-one overlaps, shadowed rules) with 120 `Hypothesis` fuzzed specs verified `0` false `SAT` verdicts and bounded CEGIS convergence in `2` iterations (`<= 3`).
- **Cross-Session Context Governance (`CR-013` / `CAPA-002`):** Codifying `DEVPROCESS.md` eliminated unverified contract assumptions (`Zero-Guesswork Contract Rule`) and prevented Russian language drift in Git commits and documentation.

## 2. Rejected Ideas
- **Updating Public `CHANGELOG.md` and `RELEASES.md` on Every Intermediate CR:** Rejected premature updates on intermediate CRs to avoid redundant commits and repeated 2-minute CPU `Ollama` doc rubric evaluations; consolidated showcase documentation updates into the single `v0.5.0` closure gate.
- **Sharing Root-Owned Docker DuckDB Files with Host Pytest Runs:** Rejected writing host `pytest` telemetry directly into `/app/data/*.duckdb` files owned by container `root`; isolated host integration telemetry paths via `AUDIT_DB_PATH`.

## 3. Unlucky Probe-Runs
- **Probe 1 (`POSTGRES_DSN` Credential Mismatch in Live RRF Test):** Initial live run defaulted to `dev:dev` instead of `.env` credentials (`dev:devpass`), failing fast with `psycopg.OperationalError`; resolved by sourcing project `.env` DSN parameters.
- **Probe 2 (`Permission denied` on Container-Owned `audit.duckdb`):** Writing host benchmark telemetry to `sandbox-init/data/audit.duckdb` failed due to container file ownership; resolved by directing host test telemetry to a user-writable DuckDB path (`EXIT_CODE: 0`).
- **Probe 3 (`E501` Line Length `102 > 100` in `benchmark.py`):** Function signature `compute_recall_at_k` exceeded 100 characters by 2 columns; wrapped signature cleanly before merging `CR-011`.

## 4. Release Chat Digest
- Implemented `tests/test_mcp_contracts.py` (`CR-010`) across all 4 repositories over real `stdio` JSON-RPC sessions.
- Built `src/interview_ops/benchmark.py`, `tests/test_rrf_benchmark.py`, and `rag_benchmarks` DuckDB telemetry (`CR-011`), passing live `hippo <-> rhino` `pgvector` + `Ollama` gates.
- Built `src/abstract_ops/adversarial.py` and `tests/test_adversarial_cegis.py` (`CR-012`) with `0` false `SAT` verdicts and `2`-iteration CEGIS convergence.
- Passed offline (`ruff`, `mypy --strict`, `pytest`) and live `Ollama` doc rubric gates across all 4 repos and pushed annotated tag `v0.5.0`.

```

---
### File: `docs/releases/v0.6.0-refine.md`
```md
# Release Refinement (`v0.6.0`) — `CR-014` .. `CR-016`

Scrum Refinement record defining scope, business goal alignment, architectural learning value, and formal Definition of Done (DoD) for `v0.6.0` (Public Release Readiness & Supply-Chain Hardening).

## Business Goal (`v0.6.0`)
Prepare and promote all four neuro-symbolic cluster repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`) from private development to public portfolio status on GitHub with zero secret/PII leakage, verified `CycloneDX` SBOM generation, up-to-date showcase metrics, and green GitHub Actions CI pipelines.

## Refined Backlog Matrix

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-014: Pre-Public Secret, PII & Hygiene Audit Gate** | All 4 repositories | Automated repository hygiene and secret/PII scanner (`tests/test_release_hygiene.py`) + staged CI / `publish_to_github.sh` verification without `uv.lock` assumptions. | Eliminates any risk of leaking personal data, real credentials, or local workstation paths (`/home/<user>/`) when flipping repositories to public. | Demonstrates automated release-readiness gating, secret/PII hygiene checks, and supply-chain hardening. | `tests/test_release_hygiene.py` green across all tracked files; `docs/ci/ci.yml` validated and ready for activation. |
| **CR-015: Public Portfolio Landing & Metrics Synchronization** | All 4 repositories | Update `README.md` and `docs/ARCHITECTURE.md` across all 4 repos with verified `v0.5.0` benchmark metrics, architecture diagrams, and reproducible quickstart steps. | Ensures hiring managers and technical reviewers immediately see empirical QA proofs (`Recall@3`, `MRR`, `0` false `SAT`, MCP `stdio`) on each repository landing page. | Aligns Level-1 (`README.md`) and Level-2 (`docs/ARCHITECTURE.md`) technical documentation with empirical telemetry. | `test_docs_quality.py` (offline + live `Ollama` rubric `>= 4/5`) green across all 4 repositories. |
| **CR-016: Public GitHub Promotion & CycloneDX SBOM CI Activation** | All 4 repositories | Execute `scripts/publish_to_github.sh` to promote `docs/ci/ci.yml -> .github/workflows/ci.yml`, set visibility to `public`, push `v0.6.0`, and verify green GitHub Actions + `CycloneDX` SBOM artifact. | Completes public release delivery with live automated CI verification and software bill of materials (`SBOM`) transparency. | Operationalizes private-to-public promotion workflows and automated `CycloneDX` SBOM generation in CI. | All 4 repositories `public` on GitHub; `.github/workflows/ci.yml` workflow green with `cyclonedx-sbom` artifact uploaded. |

```

---
### File: `docs/releases/v0.6.0-retrospective.md`
```md
# Release Retrospective — `v0.6.0` (`CR-014` .. `CR-016`: Public Release Readiness, Showcase Synchronization & Supply-Chain Hardening)

Post-release engineering analysis covering lessons learned, rejected ideas, unlucky probe-runs, and key decisions from the `v0.6.0` public release cycle.

## 1. Lessons Learned
- **Pre-Public Hygiene & PII Gate (`CR-014`):** Running an automated regex/AST hygiene audit (`tests/test_release_hygiene.py`) across all tracked files before flipping repository visibility prevented local workstation paths (`/home/<user>/`), real DSN credentials, and draft artifacts from leaking into public git history.
- **Explicit GitHub Actions Enablement on Visibility Flip (`CR-016`):** Transitioning a repository from `private` to `public` does not automatically enable GitHub Actions if permissions were previously restricted; explicitly verifying and enabling `/repos/{owner}/{repo}/actions/permissions` guarantees immediate CI execution on tag push.
- **Non-Interactive CLI Determinism (`DEVPROCESS.md`):** Enforcing `GH_PAGER=""`, `PAGER=cat`, and `git config --global core.pager cat` eliminated interactive pager hangs during batch cross-repository GraphQL and `gh` verification runs.
- **Read-Only GraphQL Showcase Verification:** Because GitHub's public GraphQL `Mutation` schema exposes `pinIssue`/`pinEnvironment` rather than user profile repository pinning, combining one-time UI pin selection with automated `viewer.pinnedItems` GraphQL assertions provides reproducible showcase observability.

## 2. Rejected Ideas
- **Keeping Legacy Experimental Repositories Public Alongside the Core Cluster:** Rejected leaving older prototypes (`InterviewOps`, `Garden`, `mcp-qa-automation-engine`, `SwagLabs`) public; privatized all legacy repositories so `github.com/spanskikh` presents a focused, verified 4-repository neuro-symbolic portfolio.
- **Assuming `uv.lock` Presence in CI Workflows:** Rejected hardcoding `uv.lock` cache/sync steps in `.github/workflows/ci.yml` because repositories use standard `pyproject.toml` editable installs (`pip install -e ".[dev]"`), which caused early CI setup failures before standardization.

## 3. Unlucky Probe-Runs
- **Probe 1 (`abstract-ops` GitHub Actions Disabled After Visibility Flip):** Initial `v0.6.0` push to `abstract-ops` did not trigger CI because Actions were disabled on the repository; resolved via `gh api -X PUT repos/spanskikh/abstract-ops/actions/permissions -f enabled=true` followed by an empty trigger commit (`Run 45045574506` -> `success`).
- **Probe 2 (`pinItem` Missing on GraphQL `Mutation` Type):** Attempting to pin profile repositories via `pinItem` returned `Field 'pinItem' doesn't exist on type 'Mutation'`; introspected `__type(name: "Mutation")` to confirm the schema boundary, pinned via UI, and verified via `viewer.pinnedItems`.
- **Probe 3 (`jq` Missing on Workstation During GraphQL Inspection):** Initial GraphQL JSON parsing failed until `app-misc/jq` was installed via `sudo emerge -av app-misc/jq`, enabling deterministic JSON filtering in shell pipelines.

## 4. Release Chat Digest
- Implemented `tests/test_release_hygiene.py` and staged `.github/workflows/ci.yml` (`CR-014`) with `CycloneDX` SBOM (`sbom.cdx.json`) artifact generation.
- Synchronized `README.md` and `docs/ARCHITECTURE.md` across all 4 repositories (`CR-015`) and passed offline + live `Ollama` doc rubric gates.
- Promoted `sandbox-init`, `abstract-ops`, `interview-ops`, and `hostel-ops` to `PUBLIC` (`CR-016`), privatized 4 legacy repositories, verified green CI runs across all 4 repos, pinned the showcase on `github.com/spanskikh`, and updated `CV5-SergeiPanskikh-AIQA_2.pdf`.

```

---
### File: `docs/releases/v0.7.0-refine.md`
```md
# Release Refinement (`v0.7.0`) — `CR-017` .. `CR-018`

Scrum Refinement record defining scope, business goal alignment, architectural learning value, and formal Definition of Done (DoD) for `v0.7.0` (Cluster-Wide Engineering Dossier & Profile Showcase).

## Business Goal (`v0.7.0`)
Establish cluster-wide architectural observability and role-tailored documentation across all four public repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`) by adding a standardized 5-section `docs/ENGINEERING_PROFILE.md` dossier enforced by `test_docs_quality.py` and launching a root GitHub profile repository (`spanskikh/spanskikh`) with a cross-repository comparison matrix.

## Refined Backlog Matrix

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-017: Standardized 5-Section Engineering Profile Dossier** | All 4 repositories | Author `docs/ENGINEERING_PROFILE.md` covering (1) Concepts & Theories, (2) Frameworks & Libraries, (3) Dev Tools & Environment, (4) Processes & Procedures, and (5) Test Approach, Tools, Environment & Metrics, and enforce via `tests/test_docs_quality.py`. | Gives Principal SDET, Test Architect, and AI QA reviewers an immediate, structured deep-dive into the theoretical foundations, tooling, SDLC governance, and empirical metrics of each project. | Enforces programmatic traceability between `docs/ENGINEERING_PROFILE.md`, `pyproject.toml`, and `README.md` metrics via deterministic AST/regex documentation gates. | `docs/ENGINEERING_PROFILE.md` exists in all 4 repos with all 5 mandatory headings; `tests/test_docs_quality.py` passes offline and live `Ollama` rubric checks. |
| **CR-018: Root GitHub Profile Showcase (`spanskikh/spanskikh`)** | `spanskikh/spanskikh` (new root profile repo) | Create and verify `spanskikh/spanskikh` locally (`private` first per `DEVPROCESS.md`) with a Mermaid cluster topology diagram, cross-repository comparison matrix linking to each `docs/ENGINEERING_PROFILE.md`, and CI link/hygiene checks before public promotion. | Provides a unified executive landing page on `https://github.com/spanskikh` directly above the 4 pinned repositories, accelerating technical screening across AI QA and Systems Test Architecture roles. | Operationalizes cluster-level documentation-as-code with automated cross-repository link validation and pre-public hygiene gating. | `spanskikh/spanskikh` promoted to `PUBLIC` with green GitHub Actions CI verifying zero broken links and zero hygiene violations; `v0.7.0` tags pushed across the cluster. |

## Next-Session Bootstrap Prompt (`v0.7.0`)

Copy and paste the block below as the opening message of the dedicated `v0.7.0` release chat session:

```text
You are resuming engineering work as Principal SDET / AI QA Architect on the `spanskikh` neuro-symbolic verification portfolio on Calculate Linux (`hippo`, `~/projects`).

### 1. Verified Baseline State (`v0.6.0` Closed & Green)
- **Public Cluster Repositories (`PUBLIC`, pinned on `[https://github.com/spanskikh](https://github.com/spanskikh)`, tagged `v0.6.0` with green GitHub Actions CI & `CycloneDX` SBOM):**
  1. `spanskikh/sandbox-init` (tag `v0.6.0`): Local-first deterministic verification harness, Z3 resource invariants, Pydantic v2, `mypy --strict`, AST/regex doc & hygiene gates, `CycloneDX` SBOM.
  2. `spanskikh/abstract-ops` (tag `v0.6.0`): Neuro-symbolic policy auditor combining Z3 SMT formal proofs, CEGIS repair loops, Hypothesis fuzzing (`0` false `SAT` verdicts across `180` adversarial/property specs), and FastMCP `stdio` contracts.
  3. `spanskikh/interview-ops` (tag `v0.6.0`): Offline hybrid lexical/semantic retrieval (Reciprocal Rank Fusion) + Z3 entity/temporal guard + CEGIS loop (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.2 ms`).
  4. `spanskikh/hostel-ops` (tag `v0.6.0`): PostgreSQL `btree_gist` exclusion constraints (`23P01` `ExclusionViolation` under concurrent TOCTOU races), Z3 interval/zero-sum invariants, and FastMCP `stdio` contracts.
- **Legacy Repositories:** `InterviewOps`, `Garden`, `mcp-qa-automation-engine`, and `SwagLabs` are all set to `PRIVATE`.
- **Release Closure Artifacts:** `docs/releases/v0.6.0-retrospective.md` and `docs/releases/v0.7.0-refine.md` are committed in all 4 repositories.

### 2. Engineering & Operational Rules (`DEVPROCESS.md`)
- **Language & Style:** Discuss in Russian with the user (informal Russian in chat), keep all repository documentation, code, docstrings, comments, and Git commit messages strictly in **English** (enforced by `LANGUAGE_DRIFT_CYRILLIC` in `tests/test_docs_quality.py`).
- **Private-First Rule:** Any new repository (specifically `spanskikh/spanskikh`) MUST be created and verified locally (`private` on GitHub, no active `.github/workflows/*.yml` until ready) and pass all hygiene/link checks BEFORE flipping visibility to `public` and activating GitHub Actions.
- **Non-Interactive CLI & Fast Offline Tests:** Always prefix `gh` commands with `GH_PAGER="" PAGER=cat`. When running `tests/test_docs_quality.py`, pass `-m "not integration"` during fast iteration so the 180s CPU `Ollama` rubric test only runs at final release sign-off.
- **Dev-Log Traceability:** Save generator/migration scripts or execution logs in `docs/dev-log/YYYYMMDD-HHMMSS_cr-XXX_<slug>.(py|md)`.

### 3. Target Scope for Release `v0.7.0` (`CR-017` .. `CR-018`)
- **CR-017 — Standardized 5-Section Engineering Profile Dossier (`docs/ENGINEERING_PROFILE.md`):**
  - Author `docs/ENGINEERING_PROFILE.md` in each of the 4 repositories covering:
    1. `## 1. Concepts and Theories`
    2. `## 2. Frameworks and Libraries`
    3. `## 3. Dev Tools and Environment`
    4. `## 4. Processes and Procedures`
    5. `## 5. Test Approach, Tools, Environment & Metrics`
  - Link `docs/ENGINEERING_PROFILE.md` from each repository's `README.md`.
  - Extend `tests/test_docs_quality.py` across all 4 repos to enforce the presence of `docs/ENGINEERING_PROFILE.md`, all 5 mandatory section headings, zero Cyrillic/placeholders, and valid relative links (plus update `RELEASES.md` and `CHANGELOG.md` for `v0.7.0`).
- **CR-018 — Root GitHub Profile Showcase (`spanskikh/spanskikh`):**
  - Create `~/projects/spanskikh` (`spanskikh/spanskikh`, initially `PRIVATE`) with `README.md` (executive positioning, Mermaid cluster topology diagram, cross-repository comparison matrix linking directly to each repo's `docs/ENGINEERING_PROFILE.md`, and live GitHub Actions CI badges), `DEVPROCESS.md`, and automated link/hygiene tests.
  - Promote `spanskikh/spanskikh` to `PUBLIC` with green CI, and push `v0.7.0` annotated tags across the cluster.


- **CR-019 — PTY Paste Cap & `DEVPROCESS.md` Sync (`CAPA-003`):** Codify `<= 1.5 KiB` PTY cap in `DEVPROCESS.md` and `tests/test_docs_quality.py`.

- **CR-020 — Consolidate Cluster Governance Docs (`CAPA-004`):** Move `DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, and `docs/releases/*` into `spanskikh/spanskikh` as SSoT and enforce `CLUSTER_DOC_DUPLICATE`.

### 4. Immediate First Step
Confirm readiness and begin with **CR-017** (generating `docs/ENGINEERING_PROFILE.md` + updating `tests/test_docs_quality.py` and `README.md` across all 4 repositories) or **CR-018** (`~/projects/spanskikh` scaffold) — ask which track to execute first or propose the deterministic generator script for CR-017.
```

```

---
### File: `docs/releases/v0.7.0-retrospective.md`
```md
# Release `v0.7.0` Retrospective

## Lessons Learned
- Consolidating shared governance docs (`DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, `docs/releases/*`) into `spanskikh/spanskikh` (`CAPA-004` / `CR-020`) eliminates 4x duplication and enforces a single source of truth.
- Meta-testing the doc auditor (`BUG-002` / `CAPA-005` / `CR-021`) closed a blind spot where sub-documents (`docs/releases/*-refine.md`) bypassed Cyrillic checks; all tracked `*.md` files are now scanned recursively.
- Keeping PTY pastes `<= 1.5 KiB` (`CAPA-003`) and Python string literals `<= 85` chars prevents terminal truncation and `ruff E501` loops.

## Rejected Ideas
- Maintaining synchronized copies of `DEVPROCESS.md` and `RELEASES.md` across 4 dev repos was rejected after SHA-256 audit exposed whitespace drift.

## Unlucky Probe-Runs
- Multi-line heredocs `> 1.5 KiB` truncated Mermaid fences in Konsole PTY (`CAPA-003`).
- `_seed_clean_repo` fixtures `< 120` bytes triggered `MISSING_REQUIRED_FILE` until expanded.

## Release Chat Digest
- Delivered `CR-017` (`docs/ENGINEERING_PROFILE.md`), `CR-018` (`spanskikh/spanskikh` showcase), `CR-019` (`CAPA-003`), `CR-020` (`CAPA-004` SSoT migration), and `CR-021` (`BUG-002` / `CAPA-005`).

```

---
### File: `docs/releases/v0.8.0-refine.md`
```md
# Release `v0.8.0` Refinement & Scope (`CR-022` .. `CR-023`)

Scrum Refinement record defining baseline state, Definition of Done (DoD), and next-session bootstrap context for `v0.8.0` (Cross-Cluster Formal Contracts, SBOM Reproducibility & Release Rubric Sign-Off).

## 1. Business Goal (`v0.8.0`)
Verify cross-repository `Z3` invariant contracts, `CycloneDX` SBOM reproducibility, and end-to-end `FastMCP` `stdio` + local `Ollama` documentation rubric sign-off (`>= 4/5`) across the 5-repository `spanskikh` cluster.

## 2. Planned Scope & Definition of Done (DoD)
- **CR-022 — Cross-Cluster `Z3` Contract & SBOM Verification Gate:** Add deterministic verification proving `CycloneDX` SBOM completeness and cross-repo schema/invariant alignment without network calls.
- **CR-023 — End-to-End `FastMCP` `stdio` & `Ollama` Rubric Release Sign-Off:** Execute full integration rubric checks (`pytest -m integration`, score `>= 4/5`) and record artifacts in `CHANGELOG.md` and `v0.8.0-retrospective.md`.

## Next-Session Bootstrap Prompt

Copy and paste the block below as the opening message of the dedicated `v0.8.0` release session:

```text
You are resuming engineering work as Principal SDET / AI QA Architect on the `spanskikh` neuro-symbolic verification portfolio on Calculate Linux (`hippo`, `~/projects`).

### 1. Verified Baseline State (`v0.7.0` Closed & Green)
- **Canonical Governance Hub (`spanskikh/spanskikh`, `PUBLIC`, tagged `v0.7.0`):** Single Source of Truth for `DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md` (`BUG-001..002`, `CAPA-001..005`), and `docs/releases/*`.
- **4 Public Dev Repositories (`PUBLIC`, tagged `v0.7.0`, green CI):**
  1. `spanskikh/sandbox-init` (`32 passed`): Deterministic verification harness, Z3 resource invariants, Pydantic v2, `mypy --strict`, `CycloneDX` SBOM, 5-section `docs/ENGINEERING_PROFILE.md`.
  2. `spanskikh/abstract-ops` (`34 passed`): Neuro-symbolic policy auditor (Z3 SMT + CEGIS repair loops + Hypothesis fuzzing + FastMCP `stdio`) + `docs/ENGINEERING_PROFILE.md`.
  3. `spanskikh/interview-ops` (`29 passed`): Offline hybrid retrieval (RRF + Z3 entity/temporal guard + CEGIS loop) + `docs/ENGINEERING_PROFILE.md`.
  4. `spanskikh/hostel-ops` (`28 passed`): PostgreSQL `btree_gist` exclusion constraints (`23P01`), Z3 interval/zero-sum invariants, FastMCP `stdio` + `docs/ENGINEERING_PROFILE.md`.

### 2. Engineering & Operational Rules (`spanskikh/DEVPROCESS.md`)
- **Language & Hygiene:** Discuss in informal Russian in chat; keep all repository docs, code, comments, and commit messages strictly in **English** (`LANGUAGE_DRIFT_CYRILLIC` scans all `*.md` recursively). Never duplicate cluster docs (`DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, `docs/releases/*`) into the 4 dev repos (`CLUSTER_DOC_DUPLICATE`).
- **PTY & Code Hygiene (`CAPA-003`):** Keep interactive shell pastes `<= 1.3 KiB` (`<= 28` lines), avoid `set -e` in interactive loops, keep `GIT_PAGER=cat` and `GH_PAGER=cat` (`gh config set pager cat`), route logs to `~/projects/<repo>/logs/`, and split Python string literals to `<= 85` chars (`ruff E501`).
- **Fast Offline Iteration:** Run `.venv/bin/ruff`, `.venv/bin/mypy --strict`, and `.venv/bin/pytest -m "not integration" -q` during development; reserve `Ollama` integration tests for `CR-023` sign-off.

### 3. Target Scope for Release `v0.8.0` (`CR-022` .. `CR-023`)
- **CR-022 — Cross-Cluster `Z3` Contract & SBOM Verification Gate:** Verify cross-repository contract invariants and `CycloneDX` SBOM reproducibility in offline CI.
- **CR-023 — End-to-End `FastMCP` `stdio` & `Ollama` Rubric Release Sign-Off:** Run full integration rubric checks (`>= 4/5`), log verification evidence in `CHANGELOG.md`, author `v0.8.0-retrospective.md` + `v0.9.0-refine.md`, and push `v0.8.0` tags across all 5 repos.

### 4. Immediate First Step
Confirm baseline `git status` across `~/projects/{sandbox-init,abstract-ops,interview-ops,hostel-ops,spanskikh}` and begin **CR-022** by inspecting existing `CycloneDX` SBOM steps and cross-repo invariant contracts.

```

---
### File: `docs/releases/v0.8.0-retrospective.md`
```md
# Release `v0.8.0` Retrospective

## Lessons Learned
- Grammar-constrained JSON Schema decoding in Ollama (`DocRubricScore.model_json_schema()` + `temperature=0.0`, `CAPA-006`) eliminates stochastic field omissions and length overflows (`BUG-003`) at token sampling time.
- CPU-only inference of `qwen2.5-coder:7b` (`5.07 GiB` on `hippo` `i5-9500`) requires `timeout >= 180.0s` for cold GGUF load + prefill.
- Editable installs (`pip install -e ".[dev]"`) in CI write PEP 610 `direct_url.json` (`file://`) links into `CycloneDX` `externalReferences`; stripping `file://` refs (`BUG-004` / `CAPA-007`) keeps SBOMs runner-agnostic and path-clean.
- Host-side live integration tests against container-configured `.env` files require explicit `127.0.0.1` DSN/URL and local `AUDIT_DB_PATH` overrides.

## Rejected Ideas
- Prompt-only length hints (`"concise string under 250 chars"`) under plain `"format": "json"` were rejected after `qwen2.5-coder:7b` omitted `interviewer_market_value`.
- Asserting `/home/` absence on raw `cyclonedx-py environment` output without stripping PEP 610 `file://` refs was rejected after failing on GitHub Actions Ubuntu runners (`BUG-004`).

## Unlucky Probe-Runs
- `httpx.ReadTimeout` at `60.0s` during cold model load on `hippo` CPU (`BUG-003`).
- `psycopg.OperationalError` and DuckDB `/app/data/` path mismatch when running integration tests outside Docker without host overrides.
- GitHub Actions `Verify & CycloneDX SBOM` failed on `/home/<user>/` inside PEP 610 `externalReferences` (`BUG-004`).

## Release Chat Digest
- Delivered `CR-022` (cross-cluster Z3 RAM budget & 12-tool namespace disjointness + `CycloneDX` SBOM CI gate), `CR-023` (`BUG-003` / `CAPA-006` + `139/139` offline + live integration sign-off), and `BUG-004` / `CAPA-007` (PEP 610 `file://` SBOM sanitization).

```

---
### File: `docs/releases/v0.9.0-refine.md`
```md
# Release `v0.9.0` Refinement Backlog

## Business Goals
1. **Primary Goal — Agentic SDLC Adoption (Zero Copy-Paste):** Introduce `~/projects/GEMINI.md` (context router acting as `SKILL.md`), `Gemini CLI` with native `FastMCP` tools, and a Human-in-the-Loop Git gate in `DEVPROCESS.md`.
2. **Secondary Goal — Unified Multi-Agent Product Orchestration:** Connect all 4 repos into a single-command `FastMCP` Supervisor/Worker pipeline (`CR-024..CR-026`).

## Two-Track Agentic Architecture & Roadmap

### Track A: Agentic SDLC (How We Build & Verify)
- **`v0.9.0`:** Root context router `~/projects/GEMINI.md` (`SKILL.md` pattern); `Gemini CLI` as primary agent (`Aider` deferred; `Ollama` stays in domain/biz features); Human-in-the-Loop Gate in `DEVPROCESS.md` (agents edit files & run `ruff`/`mypy`/`pytest`; human runs `git commit`/`tag`/`push` after `git diff`).
- **`v0.10.0`:** Autonomous pre-release audit checks (string literals <= 85 chars, path hygiene, SBOM drift, `RELEASES.md` sync) and minimal-counterexample drafting for `DEFECTS_AND_CAPA.md`.
- **`v1.0.0`:** Frozen, auditable human-supervised agentic SDLC template.

### Track B: Product Agentic Architecture (What the Cluster Ships)
- **`v0.9.0` (Last Feature Release):** `CR-024` (topology-aware integration runner), `CR-025` (`FastMCP` Supervisor/Worker chain: `sandbox-init` -> `abstract-ops` -> `interview-ops`), `CR-026` (shared `CycloneDX` PEP 610 `file://` sanitizer CLI).
- **`v0.10.0` (Harden & Observability):** Cross-agent `OpenTelemetry`/`OpenInference` `trace_id`, `PyRIT` adversarial red-teaming gates, and Golden Trace replay.
- **`v1.0.0` (Compliance Pack):** Signed Release Evidence Bundle (`EU AI Act` Art. 9/12/14/15, `ISO/IEC 42001`, `ISO/IEC 24029`).
- **`v1.X.X` (Domain Agents):** Autonomous background agents inside the 4 domain apps after `v1.0.0` freeze.

## Candidate Scope (`v0.9.0`)
- **CR-027:** Create `~/projects/GEMINI.md` + update `spanskikh/DEVPROCESS.md` (Human-in-the-Loop Gate & Track A/B roadmaps).
- **CR-024:** Host/Docker topology-aware integration runner in `sandbox-init`.
- **CR-025:** End-to-end cross-repo `FastMCP` `stdio` Supervisor/Worker orchestrator demo.
- **CR-026:** Shared `CycloneDX` PEP 610 `file://` sanitizer CLI in `sandbox-init`.

## Next-Session Bootstrap Prompt
```text
Start Release v0.9.0 for the neuro-symbolic cluster (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, SSoT hub `spanskikh`).

1. Verified v0.8.0 Baseline (All 5 GitHub Actions workflows green):
   - `sandbox-init` @ `4090ee1`, `abstract-ops` @ `b29980c`, `interview-ops` @ `104184e`, `hostel-ops` @ `0fd9e06`, `spanskikh` @ `v0.8.0`.
   - 142/142 tests passing (131 offline + 8 live integration on `hippo`/`rhino` + 3 profile/hygiene audits in `spanskikh`).

2. Constraints (`DEVPROCESS.md` + `CAPA-001..007`):
   - Primary agent: `Gemini CLI` (`FastMCP` native); `Aider` deferred; `Ollama` stays in domain/biz features only.
   - Human-in-the-Loop Gate: agents edit files and run `ruff`, `mypy --strict`, `pytest` (`logs/`); only human runs `git commit`, `git tag`, `git push` after `git diff`.
   - Keep Python string literals <= 85 chars (`ruff` E501); strip PEP 610 `file://` refs in SBOMs (`CAPA-007`); no `/home/<user>/` in tracked files.

3. First-Step Execution:
   - Read `~/projects/spanskikh/DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, `docs/releases/v0.8.0-retrospective.md`, and `docs/releases/v0.9.0-refine.md`.
   - Register Release `v0.9.0` in `RELEASES.md` with both Business Goals, then execute `CR-027` (`~/projects/GEMINI.md` + `DEVPROCESS.md` + `Gemini CLI` readiness check on `hippo`) before `CR-024`, `CR-025`, and `CR-026`.

```

---
### File: `docs/releases/v0.9.0-retrospective.md`
```md
# Release `v0.9.0` Retrospective

Post-release engineering retrospective for Release `v0.9.0` (*Agentic SDLC Adoption with Antigravity CLI `agy` & Unified `FastMCP` `stdio` Multi-Agent Product Orchestration*, `CR-027`, `CR-024`, `CR-025`, `CR-026`), implementing process controls **`CAPA-008`** and **`CAPA-009`**.

---

## Antigravity CLI (`agy` v1.5.13) Adoption in the Agentic SDLC

### 1. Root Motivation: Eliminating Copy-Paste Vibecoding Friction
Prior to `v0.9.0`, multi-repository development across the 5-repository cluster relied on manual copy-paste round-trips between chat windows and KDE Konsole terminals. Even with the `<= 1.5 KiB` PTY paste cap (`CAPA-003`), manual shell pasting introduced high cognitive overhead, repetitive context re-seeding across repositories, and ad-hoc verification commands. The primary Track A goal of `v0.9.0` was to replace manual copy-paste loops with an auditable, workspace-aware SDLC agent operating under strict human governance.

### 2. Tool Selection Rationale (`agy` v1.5.13 vs. Alternatives)
- **Antigravity CLI (`agy` v1.5.13, FastMCP-Native):** Selected as the primary coding and verification agent because it natively speaks Model Context Protocol (`agy mcp add|list|enable|disable|remove`), auto-loads workspace instruction anchors (`GEMINI.md` and `AGENTS.md` with symlink deduplication), supports explicit execution modes (`--mode plan` vs. `--mode accept-edits`), and enforces deterministic command allow/deny boundaries in `~/.config/antigravity/settings.json`.
- **Deferred & Scoped Alternatives:** `Aider` was formally deferred to avoid overlapping git-mutation workflows. Local `Ollama` (`qwen2.5-coder:7b` and `nomic-embed-text` on `hippo`) remains strictly scoped to product domain synthesis and grammar-constrained LLM-as-a-Judge evaluation (`CAPA-006`), keeping zero paid cloud API dependencies in product runtime and test suites.

### 3. Actual Usage & Two-Phase Prompting Workflow (`CAPA-008` & `CAPA-009`)
Across `CR-027`, `CR-024`, `CR-025`, and `CR-026`, `agy` was executed from the workspace root (`~/projects` with `--add-dir ~/projects`) using a disciplined two-phase gate:
1. **Phase 1 — Read-Only Plan & Contract Audit (`--mode plan`):** `agy` read `spanskikh/DEVPROCESS.md`, `spanskikh/docs/releases/v0.9.0-refine.md`, and target repository contracts (`contracts.py`, `server.py`, existing test suites per `CAPA-002`) and emitted a file-by-file implementation and verification plan without modifying disk state.
2. **Phase 2 — Accept-Edits Implementation & Logged Verification (`--mode accept-edits`):** `agy` authored the target Python modules, CLI wrappers, unit/contract tests (keeping Python string literals `<= 85` chars), and `docs/dev-log/` artifacts, executed `.venv/bin/ruff`, `.venv/bin/mypy --strict`, and `.venv/bin/pytest` via `./scripts/run_logged.sh`, updated `CHANGELOG.md`, and halted at the Human-in-the-Loop (HITL) Git boundary.

### 4. Remaining Manual Human-in-the-Loop (HITL) Perimeter
While `agy` automated contract reading, multi-file editing, and logged test execution, the human architect retained exclusive control over:
- Reviewing `git status` and `git diff` across every modified repository after Phase 2 completion.
- Executing all mutating Git lifecycle commands (`git commit`, `git tag`, `git push`), which are blocked for agents both normatively in `DEVPROCESS.md` and technically in `~/.config/antigravity/settings.json`.
- Authoring final release sign-off judgment and approving cross-repo promotion.

### 5. Verification of `CAPA-008` and `CAPA-009` Implementation
- **`CAPA-008` (Workspace Root Launch & Two-Phase Plan-Then-Edit Gate):** Implemented by tracking canonical `spanskikh/GEMINI.md` (`7dfa24e`), symlinking `~/projects/GEMINI.md` and `~/projects/AGENTS.md`, codifying `--add-dir ~/projects` and `--mode plan` -> `--mode accept-edits` in `DEVPROCESS.md` (`6b5f2a6`), and logging `CAPA-008` in `docs/DEFECTS_AND_CAPA.md`.
- **`CAPA-009` (Agent Prompt Auditability & Phase-Log Traceability):** Implemented by codifying canonical phase prompt templates and `logs/vX.Y.Z-crNNN-{plan,edit}.log` archival rules in `docs/DEFECTS_AND_CAPA.md`, `DEVPROCESS.md`, and `GEMINI.md`, and compiling the complete `v0.9.0` Phase Prompt & Log Traceability Table below.

---

## Phase Prompt & Log Traceability Table (`CAPA-009`)

| CR ID & Scope | Repository & Commit SHA(s) | Phase 1: Read-Only Plan Prompt Summary & CLI Flags | Phase 2: Accept-Edits & Verify Prompt Summary & CLI Flags | Archived Phase & Verification Log Paths |
| :--- | :--- | :--- | :--- | :--- |
| **CR-027:** Workspace Agent Anchor (`GEMINI.md`), `agy` Primary Agent & HITL Gate | `spanskikh`: `3e8ec74`, `6b5f2a6`, `7dfa24e` | `agy` readiness & governance audit (`--add-dir ~/projects`): inspect `DEVPROCESS.md`, `RELEASES.md`, `v0.9.0-refine.md`, `agy --version` (`1.5.13`), and `agy mcp list` to design `~/projects/GEMINI.md` + `AGENTS.md` symlinks and HITL Git perimeter. | `--mode accept-edits --add-dir ~/projects`: author `spanskikh/GEMINI.md` (+ workspace symlinks), update `DEVPROCESS.md` Section 4 & 5 (`CAPA-008`), register `v0.9.0` in `RELEASES.md`, and run `pytest` on `test_profile_quality.py` without running `git commit`. | `spanskikh/logs/v0.9.0-cr027-readiness.log`, `spanskikh/logs/v0.9.0-cr027-agy.log`, `spanskikh/logs/v0.9.0-cr027-verify.log`, `spanskikh/logs/v0.9.0-devprocess-agy-rules.log`, `spanskikh/logs/v0.9.0-devprocess-verify.log`, `spanskikh/logs/v0.9.0-gemini-md-git.log` |
| **CR-024:** Host/Docker Topology-Aware Integration Runner | `sandbox-init`: `38152d6` | `--mode plan --add-dir ~/projects`: inspect `sandbox-init` `server.py`, `cegis.py`, `test_cluster_live_smoke.py`, and `test_docs_quality.py` to design automatic container-to-host endpoint resolution (`ollama` / `host.docker.internal` / `/app/data/*` -> `127.0.0.1` / `<repo>/data/*`). | `--mode accept-edits --add-dir ~/projects`: implement `src/sandbox_init/topology.py`, `scripts/run_integration.sh`, `tests/test_topology.py`, and `docs/dev-log/20261123-125200_cr-024_topology-integration-runner.py`; run offline + live `hippo <-> rhino` gates. | `sandbox-init/logs/v0.9.0-cr024-plan.log`, `sandbox-init/logs/v0.9.0-cr024-edit.log`, `sandbox-init/logs/20261123-130704_cr024_ruff.log`, `sandbox-init/logs/20261123-130705_cr024_mypy.log`, `sandbox-init/logs/20261123-130705_cr024_pytest_offline.log`, `sandbox-init/logs/20261123-131220_cr024_integration_sandbox_init.log` |
| **CR-025:** Cross-Repo `FastMCP` `stdio` Supervisor/Worker Orchestrator | `sandbox-init`: `126e79b` | `--mode plan --add-dir ~/projects`: inspect `contracts.py` and `server.py` across all 4 dev repos (`CAPA-002`) to design a 4-hop `FastMCP` `stdio` Supervisor chaining `check_cluster_plan`, `audit_policy_ruleset`, `audit_cv_proposal`, and `audit_hostel_checkin`. | `--mode accept-edits --add-dir ~/projects`: implement `src/sandbox_init/orchestrator.py`, `scripts/run_supervisor_chain.sh`, `tests/test_orchestrator.py`, and `docs/dev-log/20261123-133300_cr-025_supervisor-worker-orchestrator.py`; verify `5/5` `SAT`/`UNSAT` scenarios. | `spanskikh/logs/v0.9.0-cr025-plan.log`, `sandbox-init/logs/20261123-133821_cr025_ruff.log`, `sandbox-init/logs/20261123-133821_cr025_mypy.log`, `sandbox-init/logs/20261123-133822_cr025_pytest.log`, `sandbox-init/logs/20261123-133950_cr025_supervisor_chain.log` |
| **CR-026:** Shared `CycloneDX` PEP 610 `file://` Sanitizer CLI | `sandbox-init`: `918a33f`; `abstract-ops`: `48c6354`; `interview-ops`: `ae42506`; `hostel-ops`: `0c13479` | `--mode plan --add-dir ~/projects`: inspect `.github/workflows/ci.yml` and `tests/test_sbom_and_contracts.py` across all 4 dev repos (`CAPA-007`) to extract a shared `CycloneDX` PEP 610 `file://` sanitizer module and multi-repo CLI with single-repo CI fallback. | `--mode accept-edits --add-dir ~/projects`: implement `src/sandbox_init/sbom.py`, `scripts/sanitize_sbom.sh`, `tests/test_sbom_sanitizer.py`, and `docs/dev-log/20261123-135200_cr-026_cyclonedx-sbom-sanitizer.py`; wire all 4 repos and verify `4/4` sanitized SBOMs. | `spanskikh/logs/v0.9.0-cr026-plan.log`, `sandbox-init/logs/20261123-135518_cr026_ruff.log`, `sandbox-init/logs/20261123-135518_cr026_mypy.log`, `sandbox-init/logs/20261123-135519_cr026_pytest.log`, `sandbox-init/logs/20261123-140336_cr026_sbom_sandbox_init.log` (+ `abstract_ops`, `interview_ops`, `hostel_ops` SBOM & `cr026_pytest.log` logs) |

---

## Delivered Business Value & Verified Metrics (`v0.9.0`)

- **Business Product & Operator Guide Published:** Authored [`docs/PRODUCT_GUIDE.md`](../PRODUCT_GUIDE.md) translating the cluster's Z3 SMT proofs, CEGIS repair loops, hybrid RRF search, PostgreSQL `btree_gist` concurrency locks, and `FastMCP` `stdio` Supervisor chain into concrete business workflows, prevented operational risks, and operator commands.
- **150 Offline Verification Tests Green Across 4 Dev Repositories (+3 in `spanskikh` = 153 Total):**
  - `sandbox-init` (`918a33f`): `53 passed, 3 deselected` (`ruff` `0` errors, `mypy --strict` `0` issues across 23 files).
  - `abstract-ops` (`48c6354`): `36 passed, 1 deselected` (`ruff` `0` errors, `mypy --strict` `0` issues across 14 files).
  - `interview-ops` (`ae42506`): `31 passed, 2 deselected` (`ruff` `0` errors, `mypy --strict` `0` issues across 15 files).
  - `hostel-ops` (`0c13479`): `30 passed, 2 deselected` (`ruff` `0` errors, `mypy --strict` `0` issues across 14 files).
  - `spanskikh` (`7dfa24e`): `3 passed` (`test_profile_quality.py` markdown, governance, and link/Mermaid invariants).
- **3/3 Live `hippo <-> rhino` Topology-Aware Integration Tests Green (`CR-024`):**
  - `./scripts/run_integration.sh` resolved host endpoints (`127.0.0.1:11434`, `127.0.0.1:15432`, local `DuckDB`) automatically without `.env` edits and passed all 3 live integration tests (`20261123-131220_cr024_integration_sandbox_init.log`).
- **5/5 Cross-Repo `FastMCP` `stdio` Supervisor/Worker Scenarios Green (`CR-025`):**
  - `./scripts/run_supervisor_chain.sh --scenario all --format summary` verified `1` full 4-hop `SAT` progression (`sandbox-init -> abstract-ops -> interview-ops -> hostel-ops`) and `4` deterministic per-hop `UNSAT` counterexample short-circuit proofs while asserting 12-tool `FastMCP` namespace disjointness (`20261123-133950_cr025_supervisor_chain.log`).
- **4/4 Repositories Sanitized via Shared `CycloneDX` PEP 610 `file://` CLI (`CR-026`):**
  - `./scripts/sanitize_sbom.sh --all-repos` generated, stripped PEP 610 `file://` `externalReferences`, and verified `CycloneDX` SBOMs across `sandbox-init`, `abstract-ops`, `interview-ops`, and `hostel-ops` with `verified=True` and `0` host-path leaks (`20261123-140336..140418_cr026_sbom_*.log`).

---

## Lessons Learned
- **Workspace Root Launch Prevents Rule Truncation (`CAPA-008`):** Antigravity CLI (`agy`) walks upward for `GEMINI.md` and `AGENTS.md` until it hits a `.git` directory. Launching from `~/projects` (`--add-dir ~/projects`) with symlinks pointing to `spanskikh/GEMINI.md` guarantees all 5 repositories inherit the same SSoT process rules without violating `CAPA-004` anti-duplication.
- **Two-Phase Plan-Then-Edit Eliminates Contract Guesswork (`CAPA-002` / `CAPA-008`):** Running a read-only `--mode plan` pass to inspect `contracts.py` and `server.py` across all 4 repos before writing the `CR-025` `FastMCP` `stdio` Supervisor enabled first-pass `mypy --strict` and `pytest` success across 650 lines of async MCP orchestration code.
- **Phase Prompt & Dual-Log Archival Completes Forensic Traceability (`CAPA-009`):** Pairing `./scripts/run_logged.sh` tool logs with archived Phase 1 (`-plan.log`) and Phase 2 (`-edit.log`) agent transcripts and prompt summaries makes agent-assisted releases reproducible during technical due diligence.
- **Sibling-Aware CLI Delegation with Isolated CI Fallback (`CR-026`):** Delegating `test_sbom_and_contracts.py` in `abstract-ops`, `interview-ops`, and `hostel-ops` to `sandbox-init/src/sandbox_init/sbom.py` when present in a multi-repo checkout—while retaining a lightweight local fallback for single-repo GitHub Actions runners—eliminates duplicated logic without coupling CI checkouts.

## Rejected Ideas
- **Duplicating `GEMINI.md` Inside Every Dev Repository:** Rejected because independent copies would drift and violate the `CAPA-004` / `CAPA-005` Single Source of Truth architecture; workspace-root symlinks (`~/projects/GEMINI.md` -> `spanskikh/GEMINI.md`) solved discovery cleanly.
- **Granting `agy` Autonomous `git commit` / `git push` Permissions:** Rejected to preserve a hard Human-in-the-Loop (HITL) security and quality gate over Git history and release tags.
- **Requiring Live `rhino` PostgreSQL for Offline `CR-025` Supervisor Contract Tests:** Rejected in favor of an offline-safe `stdio` harness for `hostel-ops` during unit/contract tests so the 4-hop `FastMCP` `stdio` Supervisor runs deterministically in offline CI.

## Unlucky Probe-Runs
- **Child-Directory `agy` Launch:** An early probe launched inside a child repository directory missed workspace-level `~/projects/GEMINI.md` rules due to `.git` boundary termination, directly motivating `CAPA-008`.
- **Unfiltered `pytest` Run Triggering Cold-Load Ollama Timeout (`20261123-140011_cr026_pytest_fast.log`):** Running `pytest` without `-m "not integration"` during a fast check invoked `test_live_ollama_doc_rubric_and_counterexample` against an un-warmed `Ollama` daemon and hit `httpx.ReadTimeout`, motivating an automated pre-integration `Ollama` warmup ping in `v0.10.0`.
- **Split Phase Log Destinations:** `CR-024` phase logs were written to `sandbox-init/logs/v0.9.0-cr024-{plan,edit}.log` whereas `CR-025` and `CR-026` plan logs were written to `spanskikh/logs/v0.9.0-cr02{5,6}-plan.log`, motivating `CAPA-009` standardization.

## Residual Risks & Forward Backlog (`v0.10.0`)
- **Automated Enforcement of `CAPA-009` & Pre-Release Hygiene (Track A):** `v0.10.0` will add an automated pre-release audit gate verifying phase-log archival, `<= 85` char Python string literals, `RELEASES.md` / `CHANGELOG.md` synchronization, and an `Ollama` warmup ping before live `CAPA-006` tests.
- **Cross-Agent Traceability, Red-Teaming & Business UAT (Track B):** `v0.10.0` will add `OpenTelemetry`/`OpenInference` `trace_id` propagation across `FastMCP` `stdio` hops, `PyRIT` adversarial red-teaming gates, Golden Trace replay, and an automated End-to-End Business UAT suite validating the practical workflows in [`docs/PRODUCT_GUIDE.md`](../PRODUCT_GUIDE.md) prior to `v1.0.0` freeze.

## Release Chat Digest
- Completed `CR-027` (`spanskikh` `3e8ec74`, `6b5f2a6`, `7dfa24e`: workspace `GEMINI.md` / `AGENTS.md` anchor, `agy` v1.5.13 primary agent governance, HITL Git gate), `CR-024` (`sandbox-init` `38152d6`: topology-aware integration runner), `CR-025` (`sandbox-init` `126e79b`: 4-repo `FastMCP` `stdio` Supervisor/Worker orchestrator), `CR-026` (`sandbox-init` `918a33f`, `abstract-ops` `48c6354`, `interview-ops` `ae42506`, `hostel-ops` `0c13479`: shared `CycloneDX` PEP 610 SBOM sanitizer CLI), codified `CAPA-008` and `CAPA-009`, published `docs/PRODUCT_GUIDE.md`, and refined `v0.10.0`.

```

---
### File: `docs/releases/v1.0.0-refine.md`
```md
# Release `v1.0.0` Refinement Backlog — Frozen Agentic SDLC Template & Regulatory AI Compliance Pack

Scrum Refinement record defining the verified `v0.10.0` baseline, backlog-driven two-track scope (`FEAT-006..FEAT-008` -> `CR-032..CR-034` per `CAPA-012`), formal Definition of Done (DoD), and next-session bootstrap prompt for Release `v1.0.0` (the long-term compliance freeze delivering the signed EU AI Act / ISO/IEC 42001 / ISO/IEC 24029 Release Evidence Bundle and frozen human-supervised agentic SDLC standard).

---

## 1. Business Goals (`v1.0.0`)
1. **Primary Goal — Track A (Frozen, Auditable Human-Supervised Agentic SDLC Template; [`FEAT-006`](../DEFECTS_AND_CAPA.md)):** Freeze the normative `DEVPROCESS.md`, `GEMINI.md`, and `CAPA-001..012` governance architecture with an automated SDLC conformance verifier proving zero-orphan `FEAT-XXX -> CR-XXX` traceability, two-phase `--mode plan` / `--mode accept-edits` execution logging (`CAPA-008` / `CAPA-009`), and strict Human-in-the-Loop (HITL) Git perimeter enforcement across all 5 repositories.
2. **Secondary Goal — Track B (EU AI Act / ISO 42001 / ISO 24029 Compliance Dossier & Signed SHA-256 Release Evidence Bundle; [`FEAT-007`](../DEFECTS_AND_CAPA.md), [`FEAT-008`](../DEFECTS_AND_CAPA.md)):** Publish a formal regulatory compliance dossier (`spanskikh/docs/COMPLIANCE_PACK.md`) mapping every neuro-symbolic Z3 guardrail, `DuckDB` / `PostgreSQL` audit table, `PyRIT` red-teaming gate, and Business UAT workflow to **EU AI Act Articles 9, 12, 14, 15**, **ISO/IEC 42001** (AI Management System), and **ISO/IEC 24029** (Assessment of the Robustness of Neural Networks), backed by an automated SHA-256 Release Evidence Bundle generator and verifier (`python -m sandbox_init.compliance_pack` and `./scripts/run_compliance_pack.sh`).

---

## 2. Two-Track Candidate Scope & Definition of Done (`FEAT-006..008` -> `CR-032..034`)

All candidate Change Requests below are pulled directly from the canonical `## Feature Backlog (FEAT-XXX)` in [`docs/DEFECTS_AND_CAPA.md`](../DEFECTS_AND_CAPA.md) per `CAPA-012`:

| Assigned CR | Source Backlog Item(s) in `docs/DEFECTS_AND_CAPA.md` | Track | Target Repositories |
| :--- | :--- | :--- | :--- |
| **CR-032** | [`FEAT-006`](../DEFECTS_AND_CAPA.md) (Frozen Auditable Human-Supervised Agentic SDLC Template) | Track A (Agentic SDLC Freeze) | `spanskikh`, `sandbox-init` |
| **CR-033** | [`FEAT-007`](../DEFECTS_AND_CAPA.md) (EU AI Act Art. 9/12/14/15 & ISO/IEC 42001 / 24029 Compliance Mapping Dossier) | Track B (Regulatory AI Compliance) | `spanskikh`, `sandbox-init` |
| **CR-034** | [`FEAT-008`](../DEFECTS_AND_CAPA.md) (Cryptographically Hashed SHA-256 Release Evidence Bundle Generator & Verifier) | Track B (Signed Evidence Bundle) | `sandbox-init` + all 5 repos |

### Track A — Frozen Human-Supervised Agentic SDLC Standard

- **CR-032: Frozen Agentic SDLC Conformance Verifier & `v1.0.0` Process Baseline (`spanskikh` + `sandbox-init` | implements [`FEAT-006`](../DEFECTS_AND_CAPA.md))**
  - **Backlog Linkage (`CAPA-012`):** Decomposes [`FEAT-006`](../DEFECTS_AND_CAPA.md) (frozen auditable human-supervised agentic SDLC template).
  - **Scope:**
    1. Extend `sandbox_init.release_audit` and `spanskikh/DEVPROCESS.md` with a `v1.0.0` SDLC conformance check verifying symlink topology (`~/projects/GEMINI.md` and `AGENTS.md` -> `spanskikh/GEMINI.md`), complete `CAPA-001..012` registry coverage, closed `FEAT-001..008` traceability, and retrospective/refinement completeness across `v0.1.0..v1.0.0`.
  - **Definition of Done (DoD):** SDLC conformance audit passes with `0` violations across all 5 repositories.

### Track B — Regulatory AI Compliance Dossier & SHA-256 Release Evidence Bundle

- **CR-033: EU AI Act (Art. 9/12/14/15) & ISO/IEC 42001 / 24029 Compliance Dossier (`spanskikh` + `sandbox-init` | implements [`FEAT-007`](../DEFECTS_AND_CAPA.md))**
  - **Backlog Linkage (`CAPA-012`):** Decomposes [`FEAT-007`](../DEFECTS_AND_CAPA.md) (regulatory AI compliance mapping dossier and automated control-matrix verifier).
  - **Scope:**
    1. Author `spanskikh/docs/COMPLIANCE_PACK.md` mapping the cluster's risk management (`Art. 9` -> `DEFECTS_AND_CAPA.md`, `PyRIT` red-teaming `CR-030`, CEGIS fuzzing `CR-012`), record-keeping/logging (`Art. 12` -> W3C `trace_id` `CR-029`, `DuckDB` audit tables, `run_logged.sh` `CR-009`), human oversight (`Art. 14` -> `CAPA-008` HITL Git gate & two-phase `agy` workflow), and accuracy/robustness/cybersecurity (`Art. 15` & `ISO/IEC 24029` -> Z3 SMT proofs, `Recall@3 = 0.9375` / `MRR = 1.0000`, `CycloneDX` SBOM sanitization `CAPA-007`).
  - **Definition of Done (DoD):** `spanskikh/docs/COMPLIANCE_PACK.md` published and machine-verified for article/clause coverage, English-only hygiene, and zero broken links.

- **CR-034: Signed SHA-256 Release Evidence Bundle Generator & `v1.0.0` Cluster Freeze (`sandbox-init` + all 5 repos | implements [`FEAT-008`](../DEFECTS_AND_CAPA.md))**
  - **Backlog Linkage (`CAPA-012`):** Decomposes [`FEAT-008`](../DEFECTS_AND_CAPA.md) (cryptographically hashed SHA-256 Release Evidence Bundle).
  - **Scope:**
    1. Implement `src/sandbox_init/compliance_pack.py`, `scripts/run_compliance_pack.sh`, and `tests/test_compliance_pack.py` assembling sanitized `CycloneDX` SBOMs (`4/4` repos), Golden Trace fixtures (`5/5` scenarios), `PyRIT` adversarial campaign report (`25/25` blocked), Business UAT report (`5/5` `UAT-1..UAT-5` green), and pre-release audit report into a deterministic JSON evidence bundle with SHA-256 artifact digests and tamper-detection verification (`--verify-bundle`).
    2. Synchronize `pyproject.toml` `version = "1.0.0"` and `CHANGELOG.md` across all 5 repositories (`CAPA-011`).
  - **Definition of Done (DoD):** `python -m sandbox_init.compliance_pack --verify-bundle` passes with `0` digest mismatches; all 5 repositories verified at `v1.0.0` and ready for final human `git tag v1.0.0` sign-off.

---

## Next-Session Bootstrap Prompt

Copy and paste the block below as the opening message of the dedicated `v1.0.0` release session (launching `agy` from `~/projects` per `CAPA-008`):

```text
Start Release v1.0.0 (Frozen Agentic SDLC Template & EU AI Act / ISO 42001 / ISO 24029 Compliance Pack) for the `spanskikh` neuro-symbolic verification cluster (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, SSoT hub `spanskikh`).

1. Verified v0.10.0 Baseline (All 5 repositories clean, synchronized & green):
   - Release & Package Versions (`CAPA-011`):
     * `spanskikh` @ `v0.10.0` (`pyproject.toml` version `0.10.0`; `CAPA-001..012`, `FEAT-001..005` Verified & Released, `FEAT-006..008` seeded in `docs/DEFECTS_AND_CAPA.md`)
     * `sandbox-init` @ `v0.10.0` (`pyproject.toml` version `0.10.0`; `CR-028..CR-031`)
     * `abstract-ops` @ `v0.10.0` (`pyproject.toml` version `0.10.0`; `CR-029..CR-031`)
     * `interview-ops` @ `v0.10.0` (`pyproject.toml` version `0.10.0`; `CR-029..CR-031`)
     * `hostel-ops` @ `v0.10.0` (`pyproject.toml` version `0.10.0`; `CR-029..CR-031`)
   - Verified Metrics:
     * 166 offline unit/contract/hygiene tests passing across the 4 dev repos (`69` in `sandbox-init`, `36` in `abstract-ops`, `31` in `interview-ops`, `30` in `hostel-ops`) + `3` profile quality tests in `spanskikh` (`169/169` offline checks total).
     * 5/5 End-to-End Business UAT scenarios (`UAT-1..UAT-5` traced to `docs/PRODUCT_GUIDE.md`) passing via `./scripts/run_business_uat.sh --scenario all --format summary`.
     * 25/25 `PyRIT`-style adversarial red-teaming attacks across 5 families blocked (`false_sat_escapes=0`) via `./scripts/run_redteam_gate.sh --format summary`.
     * 5/5 W3C TraceContext / `OpenInference`-correlated `FastMCP` `stdio` Supervisor scenarios and `5/5` offline Golden Trace replays (`mismatches=0`) passing via `./scripts/run_supervisor_chain.sh` and `python -m sandbox_init.orchestrator --verify-golden`.
     * 5/5 repositories passing autonomous pre-release audit (`0` violations, `target_version=0.10.0`, `phase_logs=8`) via `./scripts/run_release_audit.sh --all-repos --target-version 0.10.0`.
     * 4/4 `CycloneDX` SBOMs sanitized and verified (`0` PEP 610 `file://` or `/home/<user>/` leaks) via `./scripts/sanitize_sbom.sh --all-repos`.

2. Mandatory Process & CAPA Constraints (`DEVPROCESS.md` + `CAPA-001..012`):
   - Primary Agent (`CAPA-008`): Launch Antigravity CLI (`agy` v1.5.13) from `~/projects` (`--add-dir ~/projects`) so `~/projects/GEMINI.md` + `AGENTS.md` load `spanskikh/GEMINI.md`.
   - Two-Phase Plan-Then-Edit Gate & Prompt/Log Archival (`CAPA-008` / `CAPA-009`): For every CR (`CR-032..CR-034`, mapped from `FEAT-006..FEAT-008` per `CAPA-012`), run Phase 1 (`--mode plan`, routed to `logs/v1.0.0-crNNN-plan.log`) before Phase 2 (`--mode accept-edits`, routed to `logs/v1.0.0-crNNN-edit.log`), and archive both phase prompt summaries and log paths for the `v1.0.0` retrospective.
   - Defect Sync, CI Python Fallback & Version Sync (`CAPA-010` / `CAPA-011`): Register any discovered `BUG-XXX` or `CAPA-XXX` in `spanskikh/docs/DEFECTS_AND_CAPA.md`, use `PYTHON_BIN -> .venv/bin/python -> python3 -> python` fallback in shell scripts, and bump `pyproject.toml` `version = "1.0.0"` across all 5 repositories before tagging.
   - Human-in-the-Loop (HITL) Git Gate (`CAPA-008`): Agents edit files and run `.venv/bin/ruff`, `.venv/bin/mypy --strict`, and `.venv/bin/pytest` via `./scripts/run_logged.sh`; NEVER run `git commit`, `git tag`, or `git push`.
   - Code & Artifact Hygiene: Strictly English-only Git files (`CAPA-002` / `CAPA-005`), Python string literals `<= 85` chars (`ruff E501`), `PAGER=cat GIT_PAGER=cat GH_PAGER=cat`, zero `/home/<user>/` paths, and `CAPA-006` grammar-constrained decoding for `Ollama` judges.

3. First-Step Execution:
   - Read `~/projects/spanskikh/DEVPROCESS.md`, `~/projects/spanskikh/GEMINI.md`, `~/projects/spanskikh/RELEASES.md`, `~/projects/spanskikh/docs/DEFECTS_AND_CAPA.md`, `~/projects/spanskikh/docs/PRODUCT_GUIDE.md`, `~/projects/spanskikh/docs/releases/v0.10.0-retrospective.md`, and `~/projects/spanskikh/docs/releases/v1.0.0-refine.md`.
   - Register Release `v1.0.0` (`CR-032..CR-034` linked to `FEAT-006..FEAT-008`) in `spanskikh/RELEASES.md`, then execute Phase 1 (`--mode plan`) for `CR-032..CR-034`.
```

```

---
### File: `GEMINI.md`
```md
# Workspace Agent Instructions (`~/projects/GEMINI.md`)

Workspace-wide instruction anchor for the `spanskikh` neuro-symbolic verification cluster (`spanskikh`, `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`).

## 1. Single Source of Truth (SSoT)
- **Canonical Process Standard:** Read and follow `~/projects/spanskikh/DEVPROCESS.md` as the authoritative SSoT before editing any repository.
- **Canonical Governance Registry:**
  - Release roadmap & CR traceability: `~/projects/spanskikh/RELEASES.md`
  - Defect log, preventive rules (`CAPA-001..012`) & feature backlog (`FEAT-XXX`): `~/projects/spanskikh/docs/DEFECTS_AND_CAPA.md`
  - Business product & operator workflows: `~/projects/spanskikh/docs/PRODUCT_GUIDE.md`
  - Retrospectives & refinement backlogs (`FEAT-XXX -> CR-XXX`): `~/projects/spanskikh/docs/releases/`
- **Anti-Duplication (`CAPA-004` / `CAPA-005`):** Never duplicate `DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, or `docs/releases/*` inside the 4 dev repos (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`).
- **Rule Discovery Compatibility (`CAPA-008`):** `~/projects/GEMINI.md` and `~/projects/AGENTS.md` symlink to `spanskikh/GEMINI.md`. Antigravity CLI (`agy`) auto-loads both `GEMINI.md` and `AGENTS.md` and deduplicates by resolved path; note that directory walk-up stops at a child repository's `.git` boundary, so launch workspace-wide sessions from `~/projects` (`--add-dir ~/projects`) or explicitly read `~/projects/spanskikh/DEVPROCESS.md`.

## 2. Agent Roles, Two-Phase Protocol & Traceability
- **Primary Coding & Verification Agent:** Antigravity CLI (`agy` v1.5.13, FastMCP-native). User-level allow/deny command permissions are enforced in `~/.config/antigravity/settings.json`.
- **Workspace Root Launch (`--add-dir ~/projects`, `CAPA-008`):** Launch `agy` from `~/projects` (or pass `--add-dir ~/projects`) to load `~/projects/GEMINI.md`, access `spanskikh/` SSoT files, and edit target dev repos without workspace-boundary truncation.
- **Two-Phase Plan-Then-Edit Gate (`CAPA-008`):**
  - **Phase 1 (`--mode plan`):** Fast read-only pass inspecting `DEVPROCESS.md`, `docs/releases/vX.Y.Z-refine.md`, and target contracts (`models.py`, `contracts.py`, `server.py`, tests per `CAPA-002`) routed to `logs/vX.Y.Z-crNNN-plan.log`.
  - **Phase 2 (`--mode accept-edits`):** Execute approved edits, persist `docs/dev-log/` artifact, run `./scripts/run_logged.sh` verification gates (`ruff`, `mypy --strict`, `pytest`), update `CHANGELOG.md`, and route output to `logs/vX.Y.Z-crNNN-edit.log`.
- **Prompt & Phase-Log Auditability (`CAPA-009`):** Archive exact Phase 1 and Phase 2 prompt summaries, CLI flags, commit SHAs, and `logs/vX.Y.Z-crNNN-{plan,edit}.log` paths for every CR in `docs/releases/vX.Y.Z-retrospective.md`.
- **Mandatory Defect/CAPA Sync, CI Python Fallback, Version Sync & Backlog Intake (`CAPA-010..012`):** Register every `BUG-XXX`, `CAPA-XXX`, and feature request (`FEAT-XXX`) in `~/projects/spanskikh/docs/DEFECTS_AND_CAPA.md` (pulling `FEAT-XXX` into `docs/releases/vX.Y.Z-refine.md` to form `CR-XXX` items per `CAPA-012`), use `PYTHON_BIN -> .venv/bin/python -> python3 -> python` fallback in shell wrappers (`CAPA-010`), and synchronize `[project].version = "X.Y.Z"` in `<repo>/pyproject.toml` whenever a repo changes in release/patch `vX.Y.Z` (`CAPA-011`).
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
- **Zero-Guesswork Contract Rule (`CAPA-002`):** Always inspect `models.py` and `server.py` before writing MCP clients or tests. Preserve 12-tool FastMCP namespace disjointness across the 4 dev repos.

## 5. Toolchain, Code Style & Verification Gates
- **Local `.venv/bin/` First:** Run `.venv/bin/ruff`, `.venv/bin/mypy --strict`, and `.venv/bin/pytest` inside each repository.
- **`ruff` E501 String Literal Cap:** Keep Python string literals `<= 85` characters (`ruff format` does not wrap long string literals, causing `E501 > 100`).
- **Strict Typing:** `mypy --strict` must pass with `0` errors across `src` and `tests`.
- **Log Routing (`CAPA-003`):** Route all `ruff`, `mypy`, and `pytest` outputs to `logs/` (via `./scripts/run_logged.sh <task> -- <cmd>` or `logs/<name>.log`) and print at most `15` summary lines to stdout. Never write temporary files to system `/tmp` (use `~/projects/tmp/` for scratchpad helpers).
- **Non-Interactive Shell Hygiene:** Always set `PAGER=cat GIT_PAGER=cat GH_PAGER=cat` in automated commands; never paste `set -e` into multi-line interactive shells.

## 6. Hygiene, Language & SBOM Rules
- **English-Only Git Artifacts (`CAPA-002` / `CAPA-005`):** All Git-tracked code, comments, docstrings, and Markdown files must be strictly in English with zero Cyrillic characters and zero unfinished placeholder markers (forbidden by automated doc audits).
- **Zero Hardcoded Home Paths:** Never write hardcoded `/home/<user>/` or `/Users/<user>/` paths or secrets (`ghp_...`, `sk-...`) in tracked files or generated artifacts; always use `~/` or relative paths.
- **SBOM PEP 610 Sanitization (`CAPA-007`):** Strip local `file://` `externalReferences` from `CycloneDX` SBOM outputs before asserting path hygiene or publishing artifacts.
- **Stateful DDL Safety (`CAPA-001`):** Never rely on `CREATE TABLE IF NOT EXISTS` to evolve constraints or indexes on existing PostgreSQL/DuckDB tables; use idempotent catalog checks (`pg_constraint`, `pg_indexes`) and verify against live `rhino` integration tests.

```

---
### File: `pyproject.toml`
```toml
[project]
name = "spanskikh-profile"
version = "0.10.1"
description = "Root GitHub Profile Showcase for the spanskikh Neuro-Symbolic Verification Cluster"
requires-python = ">=3.12"
dependencies = ["pydantic>=2.9.0"]

[project.optional-dependencies]
dev = ["pytest>=8.3.0", "mypy>=1.11.0", "ruff>=0.6.0"]

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.mypy]
strict = true
python_version = "3.12"

```

---
### File: `.pytest_cache/README.md`
```md
# pytest cache directory #

This directory contains data from the pytest's cache plugin,
which provides the `--lf` and `--ff` options, as well as the `cache` fixture.

**Do not** commit this to version control.

See [the docs](https://docs.pytest.org/en/stable/how-to/cache.html) for more information.

```

---
### File: `README.md`
```md
# Sergei Panskikh — Senior AI QA / SDET & Neuro-Symbolic Systems Architect

**Deterministic verification engineering for LLM systems:** replacing prompt-hope and flaky AI evals with **formal `Z3` SMT proofs (`unsat_core()`)**, **`Pydantic v2` structural contracts**, **`PostgreSQL btree_gist` concurrency guards**, **thread-safe `DuckDB` telemetry**, **bounded `CEGIS` repair**, **`Hypothesis` property fuzzing**, **sanitized `CycloneDX` SBOMs**, and **two-phase black-box audit governance (`CAPA-014`)** — running 100% locally with zero paid cloud API dependencies.

> **For Hiring Managers & Principal Architects (30-Second Portfolio Brief):** This hub is the Single Source of Truth (SSoT) for a 4-product neuro-symbolic verification cluster (`v0.10.1`, `197` offline product verification tests + hub governance gates, `0` `ruff` / `mypy --strict` errors). Every product repository builds cleanly from public `python:3.12-slim` non-root containers and runs an offline end-to-end verification demo in under 60 seconds (`FEAT-011`) while maintaining an auditable boundary between deterministic offline CI harnesses and live local `Ollama` / `PostgreSQL` integration suites (`CAPA-014`).

---

## Governance, Architecture & Executive Navigation (`v0.10.1`)

- **Cluster Architecture & Verification Stack:** [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — Two-node vs. standalone offline topology, 12-tool `FastMCP` `stdio` namespace contract, `Z3` / `PostgreSQL` / `DuckDB` oracle stack, and standards alignment.
- **Business Product & Operator Guide:** [`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md) — Stakeholder workflows (`UAT-1..UAT-5`), prevented operational risks, and 4-hop `FastMCP` Supervisor commands.
- **SDLC, Defect/CAPA & Release SSoT:** [`DEVPROCESS.md`](DEVPROCESS.md) · [`RELEASES.md`](RELEASES.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`docs/DEFECTS_AND_CAPA.md`](docs/DEFECTS_AND_CAPA.md) (`BUG-001..009`, `CAPA-001..014`, `FEAT-001..011`) · [`docs/releases/v0.10.0-retrospective.md`](docs/releases/v0.10.0-retrospective.md)

```mermaid
flowchart TB
    SI["A1: spanskikh/sandbox-init (v0.10.1) — Z3 Capacity, FastMCP Supervisor, Red-Team & SBOM Gate"]
    AO["B1: spanskikh/abstract-ops (v0.10.1) — Z3 Priority Policy Auditor & CEGIS Repair Loop"]
    IO["C1: spanskikh/interview-ops (v0.10.1) — Hybrid RRF Retrieval & Z3 Anti-Hallucination Guard"]
    HO["D1: spanskikh/hostel-ops (v0.10.1) — PostgreSQL btree_gist (23P01), Clean-State & Z3 Ledger"]
    SI --> AO
    SI --> IO
    SI --> HO
```

---

## 4-Repository Portfolio Matrix (`v0.10.1`)

Every product ships a standardized 5-section `docs/ENGINEERING_PROFILE.md`, `docs/ARCHITECTURE.md`, non-root `python:3.12-slim` Docker setup, and an offline standalone demo (`FEAT-011`):

| Repo & Live CI | Release (`v0.10.1`) | System Architecture Pattern | Deterministic Verification Oracle | Verified Offline Suite & Standalone Quickstart (`FEAT-011`) |
| :--- | :--- | :--- | :--- | :--- |
| **A1: [`spanskikh/sandbox-init`](https://github.com/spanskikh/sandbox-init)**<br>[Architecture](https://github.com/spanskikh/sandbox-init/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/sandbox-init/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/sandbox-init/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/sandbox-init/actions/workflows/ci.yml) | `v0.10.1`<br>(`aa2bf73`) | 4-hop `FastMCP` `stdio` Supervisor/Worker control plane, W3C `trace_id` Golden Replay (`CR-029`), `PyRIT`-style red-team runner (`CR-030`), AST pre-release auditor (`CR-028`), shared `CycloneDX` sanitizer (`CR-026`) | `Z3` multi-node RAM & anti-affinity SMT solver, `Hypothesis` topology fuzzer, thread-safe `DuckDB` audit store (`BUG-009`), PEP 610 SBOM hygiene (`CAPA-007`) | `75` offline tests (`0` `ruff`/`mypy --strict` errors), `25/25` red-team blocks, `5/5` Golden Replays & UATs.<br>`PYTHONPATH=src .venv/bin/python -m sandbox_init.orchestrator --scenario all --format summary` (or `docker compose up --build`) |
| **B1: [`spanskikh/abstract-ops`](https://github.com/spanskikh/abstract-ops)**<br>[Architecture](https://github.com/spanskikh/abstract-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/abstract-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/abstract-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/abstract-ops/actions/workflows/ci.yml) | `v0.10.1`<br>(`311594e`) | RBAC & financial underwriting policy verifier + bounded `CEGIS` self-correction loop (`max_iters=5`) exposed over `FastMCP` `stdio` | `Z3` priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`, `BUG-008`), real `unsat_core()`, MFA invariant proof, `Hypothesis` fuzzing, thread-safe `DuckDB` (`BUG-009`) | `47` offline tests (`0` `ruff`/`mypy --strict` errors), `0` false `SAT` across `180` adversarial/fuzz specs.<br>`.venv/bin/python -m abstract_ops.cegis --offline-demo` (or `docker compose run --rm auditor`) |
| **C1: [`spanskikh/interview-ops`](https://github.com/spanskikh/interview-ops)**<br>[Architecture](https://github.com/spanskikh/interview-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/interview-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/interview-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/interview-ops/actions/workflows/ci.yml) | `v0.10.1`<br>(`7a7868b`) | Grounded Hybrid RAG (`pgvector` + `tsvector` `RRF k=60` / `InMemoryHybridEngine`) + `CEGIS` CV & technical-claim fact-checker over `FastMCP` `stdio` | `Pydantic v2` date-order validator (`start_year <= end_year`), longest-match lexical guard (SSOT + `job_description` + canonical tech lexicon, `BUG-007`), `Z3` `assert_and_track` + `unsat_core()`, `Hypothesis` property tests | `44` offline tests (`0` `ruff`/`mypy --strict` errors); live `pgvector` benchmark `Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.22 ms`.<br>`PYTHONPATH=src .venv/bin/python -m interview_ops.cegis --offline-demo` (or `docker compose run --rm rag-qa`) |
| **D1: [`spanskikh/hostel-ops`](https://github.com/spanskikh/hostel-ops)**<br>[Architecture](https://github.com/spanskikh/hostel-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/hostel-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/hostel-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/hostel-ops/actions/workflows/ci.yml) | `v0.10.1`<br>(`dc4e07f`) | Transactional OLTP hospitality check-in, housekeeping state machine, and triple-entry accounting verifier over `FastMCP` `stdio` | `Z3` zero-sum ledger conservation + authoritative DB `clean_state` gate (`BUG-006`) + `unsat_core()`, optimistic SQL `WHERE clean_state = 'CLEAN'`, `PostgreSQL btree_gist` range exclusion (`23P01`, `BUG-001`) | `31` offline tests (`0` `ruff`/`mypy --strict` errors); `0.0%` live concurrent double-booking escape.<br>`PYTHONPATH=src .venv/bin/python -m hostel_ops.cegis --offline` |
| **E1: `logistics-ops`**<br>*(Planned — `v1.1.0` Domain Extension, post-`v1.0.0` freeze)* | `v1.1.0`<br>*(Planned)* | Supply-chain routing, warehouse slot scheduling, and B2B SLA compliance under hard capacity/time-window constraints; plugs into the existing `FastMCP` `stdio` Supervisor/Worker bus, W3C/`DuckDB` telemetry, and SHA-256 release evidence bundle without changing platform core | `Z3` spatio-temporal & capacity solver + `Pydantic v2` structural contracts + bounded `CEGIS` repair loop | Horizontal extensibility target after `v1.0.0` compliance freeze (no repository published yet; inherits `CAPA-001..014`, `FEAT-011` standalone containerization, and `CycloneDX` SBOM gates out of the box). |

> **Horizontal Domain Scalability:** Because orchestration (`FastMCP` `stdio` Supervisor/Worker), distributed observability (W3C `trace_id` + thread-safe `DuckDB` telemetry), supply-chain hygiene (`CycloneDX` SBOM sanitization), and release compliance evidence (`v1.0.0` SHA-256 bundle) are decoupled from domain verifiers, new verticals such as `logistics-ops` (`v1.1.0`) onboard by registering a disjoint `FastMCP` worker + `Z3` oracle with zero changes to the platform core.

---

## Core Engineering Pillars (AI QA / SDET + Systems Architecture)

- **Zero-Trust LLM Boundaries:** LLMs are treated strictly as untrusted proposal generators (`Pydantic v2` JSON Schema grammar decoding). Acceptance (`SAT`) or rejection (`UNSAT` + `unsat_core()` + counterexample) is decided exclusively by deterministic `Z3` SMT proofs, relational database constraints (`PostgreSQL btree_gist`), and `FastMCP` `stdio` contract tests.
- **Two-Phase Black-Box Audit Governance (`CAPA-014`):** Major and hardening releases undergo an isolated zero-context **Phase A Discovery Audit** (`create-audit-bundle.sh`) from End-User and Staff AI QA Architect personas, followed by regression-tested remediation (`BUG-006..009`, `FEAT-011`) and a **Phase B Verification Re-Audit** + portfolio hub audit before tagging/pushing.
- **Evaluating the Evaluator ("Who Tests the Tests?"):** Every verification oracle (AST/regex `*.md` & `*.py` hygiene auditor, duplicate-`CHANGELOG` detector, `Z3` verifiers, and `CAPA-006` grammar-constrained `Ollama` doc rubric) is mutation-tested against seeded defect counterexamples and `Hypothesis` property fuzzing.
- **Honest Verification Scope & Regulatory Alignment:** Offline CI harnesses (`httpx.MockTransport` + real `Z3` + embedded `DuckDB`) are explicitly distinguished from live local `Ollama` + `PostgreSQL` `@pytest.mark.integration` benchmarks. Controls map directly to **EU AI Act (Art. 9/12/14/15)**, **ISO/IEC 42001**, **ISO/IEC 24029**, **GDPR/BDSG**, and **CycloneDX** SBOM provenance (`CAPA-007`).

```

---
### File: `RELEASES.md`
```md
# Product Releases & Business Value Traceability (`RELEASES.md`)

Official release roadmap and business-value traceability matrix across the local neuro-symbolic verification cluster (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`).

---

## Release `v0.10.1` (Hardening & Black-Box Audit Remediation Patch — 2026-11-29)
- **Primary Business Goal — Two-Phase Black-Box Audit Remediation & Standalone Onboarding ([`BUG-006..009`](docs/DEFECTS_AND_CAPA.md), [`CAPA-014`](docs/DEFECTS_AND_CAPA.md), [`FEAT-011`](docs/DEFECTS_AND_CAPA.md)):** Close every security, logic, concurrency, SMT diagnostic, and onboarding defect uncovered by the independent zero-context Phase A Black-Box Audit (`2026-11-28`), enforce full-tree `*.py` English-only hygiene and duplicate-header `CHANGELOG.md` rejection (`CAPA-014`), deliver standalone `python:3.12-slim` non-root containers and offline demo quickstarts across all 4 product repositories (`FEAT-011`), synchronize `[project].version = "0.10.1"` across all 5 repositories (`CAPA-011`), and generate Phase B Verification Re-Audit bundles plus a portfolio-wide black-box audit bundle for `spanskikh/spanskikh`.
- **Governance & Evidence Links:** [`CHANGELOG.md`](CHANGELOG.md) | [`docs/DEFECTS_AND_CAPA.md`](docs/DEFECTS_AND_CAPA.md) (`BUG-006..009`, `CAPA-014`, `FEAT-011` `RESOLVED / VERIFIED`) | [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | [`DEVPROCESS.md`](DEVPROCESS.md) (`Two-Phase Black-Box Audit Gate`) | **Next Major Refinement (`v1.0.0`):** [`docs/releases/v1.0.0-refine.md`](docs/releases/v1.0.0-refine.md)

| Defect / CAPA / Feature ID | Repository & Tag / Commit | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / Verified Metrics (`v0.10.1`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **BUG-006, CAPA-014, FEAT-011: Authoritative DB Clean-State Gate & Standalone Onboarding** | `hostel-ops` (`dc4e07f`, `v0.10.1`) | Pass authoritative PostgreSQL `clean_state` into `verify_checkin_event`, guard `commit_verified_checkin` with `WHERE clean_state = 'CLEAN'`, emit real Z3 `unsat_core()` diagnostics, enforce `*.py` Cyrillic & changelog header gates, and ship standalone Docker + `--offline` demo. | Closes DB-state bypass / TOCTOU gap where caller-supplied room status could mask a `DIRTY` bed, and enables zero-knowledge local execution. | Coupling database-authoritative state reads with Z3 `assert_and_track` / `unsat_core()` and optimistic SQL predicates. | Verified (`dc4e07f`): `31 passed, 2 deselected` (`ruff` `0`, `mypy --strict` `0` in `src`); `test_bug006_clean_state_gate.py` & `python -m hostel_ops.cegis --offline` green. |
| **BUG-007, CAPA-014, FEAT-011: Job-Description Skill Guard, Date Order & Standalone Onboarding** | `interview-ops` (`7a7868b`, `v0.10.1`) | Index `job_description` tokens and `CANONICAL_TECH_LEXICON` in `verify_against_ssot`, enforce `start_year <= end_year` via Pydantic `@model_validator`, emit real Z3 `unsat_core()`, add `Hypothesis` property & CEGIS failure tests, and ship standalone Docker + `--offline-demo`. | Eliminates free-text skill sneak-in hallucinations from job descriptions and enforces chronological soundness at the schema boundary. | Longest-match lexical grounding combined with tracked Z3 `unsat_core()` and property-based fuzzing over arbitrary text payloads. | Verified (`7a7868b`): `44 passed, 2 deselected` (`ruff` `0`, `mypy --strict` `0` across 16 files); `10` new `test_bug007_anti_hallucination.py` tests & `--offline-demo` green. |
| **BUG-008, BUG-009, CAPA-014, FEAT-011: Priority-Ordered Z3 Semantics & Thread-Safe DuckDB** | `abstract-ops` (`311594e`, `v0.10.1`) | Encode priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`) with real Z3 `unsat_core()`, align `DEFAULT_MAX_ITERS = 5`, add `DuckDB` parent-dir bootstrap + per-path `threading.Lock` retry backoff, separate mock vs live benchmarks, and ship standalone Docker + `--offline-demo`. | Fixes unsound unequal-priority policy shadowing/conflict checks and prevents `duckdb.IOException` crashes under concurrent MCP calls. | Effective-activation SMT encoding for prioritized rule engines and synchronized embedded analytical persistence. | Verified (`311594e`): `47 passed, 1 deselected` (`ruff` `0`, `mypy --strict` `0` across 16 files); `test_bug008_priority_semantics.py`, `test_bug009_duckdb_concurrency.py`, & `--offline-demo` green. |
| **BUG-009, CAPA-014, FEAT-011: Thread-Safe DuckDB, Genuine UAT Loop & Standalone Onboarding** | `sandbox-init` (`aa2bf73`, `v0.10.1`) | Add `DuckDB` parent-dir bootstrap and per-path `threading.Lock` with retry backoff, replace hardcoded UAT metrics with genuine bounded execution, enforce `*.py` Cyrillic & duplicate-header gates, and ship standalone `python:3.12-slim` non-root Docker Compose + offline 5-scenario demo. | Eliminates concurrent audit-store lock failures and makes the 4-hop FastMCP Supervisor demo runnable standalone with zero paid API keys. | Thread-safe embedded `DuckDB` serialization (`ThreadPoolExecutor` + fault-injection proofs) and honest mock-vs-live verification framing. | Verified (`aa2bf73`): `75 passed, 3 deselected` (`ruff` `0`, `mypy --strict` `0` across 32 files); `test_bug009_duckdb_concurrency.py` & `15/15` hygiene tests green. |
| **CAPA-014 & CAPA-011: Portfolio Hub Closeout, Architecture SSoT & Phase B Audit Bundles** | `spanskikh` (`0.10.1`) | Close out `BUG-006..009`, `CAPA-014`, and `FEAT-011` in `DEFECTS_AND_CAPA.md`, record `v0.10.1` metrics in `RELEASES.md` & `CHANGELOG.md`, author `docs/ARCHITECTURE.md`, sharpen `README.md` for hiring managers/principal architects, sync `pyproject.toml` to `0.10.1`, and generate Phase B + portfolio black-box audit bundles. | Aligns the LinkedIn portfolio entrypoint with verified `v0.10.1` code across all 4 repos (`197` product offline tests + hub gates) and institutionalizes two-phase black-box audits. | Portfolio-wide SSoT governance, honest offline-vs-live verification boundaries, and zero-context verification re-auditing. | Verified: `197` offline product tests (`75+47+44+31`) + `spanskikh` profile/hygiene gates (`ruff`, `mypy --strict`, `pytest`) green (`0` errors); `5/5` audit bundles generated. |

---

## Release `v0.10.0` (Released — 2026-11-23)
- **Primary Business Goal — Track A (Autonomous Pre-Release Audit, Ollama Warmup & `CAPA-009..012` Enforcement; [`FEAT-001`](docs/DEFECTS_AND_CAPA.md), [`FEAT-002`](docs/DEFECTS_AND_CAPA.md)):** Automate pre-release hygiene auditing across all 5 repositories (`python -m sandbox_init.release_audit` and `./scripts/run_release_audit.sh` enforcing Python string literals `<= 85` chars, zero `/home/<user>/` or secret leaks, `pyproject.toml` version sync per `CAPA-011`, `DEFECTS_AND_CAPA.md` registration per `CAPA-010`, `CycloneDX` SBOM parity per `CAPA-007`, `RELEASES.md` <-> `CHANGELOG.md` sync, and `CAPA-009` phase-log completeness) and add a deterministic `Ollama` CPU warmup preflight (`qwen2.5-coder:7b` and `nomic-embed-text`) prior to `CAPA-006` live integration tests.
- **Secondary Business Goal — Track B (Cross-Agent Observability, Adversarial Red-Teaming & End-to-End Business UAT; [`FEAT-003`](docs/DEFECTS_AND_CAPA.md), [`FEAT-004`](docs/DEFECTS_AND_CAPA.md), [`FEAT-005`](docs/DEFECTS_AND_CAPA.md)):** Propagate W3C / `OpenInference` `trace_id` correlation across all 4 `FastMCP` `stdio` Supervisor/Worker hops with offline Golden Trace replay, enforce a `PyRIT`-style adversarial red-teaming gate (`0` false `SAT` escapes), and deliver the End-to-End Business UAT suite (`UAT-1..UAT-5`) validating all stakeholder workflows in [`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md).
- **Retrospective:** [`docs/releases/v0.10.0-retrospective.md`](docs/releases/v0.10.0-retrospective.md) | **Refinement Record:** [`docs/releases/v0.10.0-refine.md`](docs/releases/v0.10.0-refine.md) | **Defect & CAPA Backlog (`FEAT-001..008`):** [`docs/DEFECTS_AND_CAPA.md`](docs/DEFECTS_AND_CAPA.md) | **Business Product Guide:** [`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md) | **Next Refinement (`v1.0.0`):** [`docs/releases/v1.0.0-refine.md`](docs/releases/v1.0.0-refine.md)

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-028: Pre-Release Audit CLI, `CAPA-009` Gate & `Ollama` Warmup (`FEAT-001`, `FEAT-002`)** | `sandbox-init`, `spanskikh` | Implement `src/sandbox_init/release_audit.py` + `scripts/run_release_audit.sh`, add `warmup_ollama_models` (`--warmup-ollama`) in `sandbox_init.topology` & `scripts/run_integration.sh`, and unify `CAPA-010` `PYTHON_BIN` fallback across shell wrappers. | Automates pre-release governance gates (`CAPA-007..012`) and eliminates cold-load `Ollama` timeouts before live `CAPA-006` rubric/RAG tests. | AST/git-tree release-readiness verification and deterministic local LLM keep-alive preflight engineering. | Verified: Pre-release audit CLI passes across all 5 repos (`target_version=0.10.0`, `phase_logs=8`, `0` violations) and rejects seeded counterexamples; `Ollama` warmup preflight verified (`60` offline tests green). |
| **CR-029: Cross-Agent `OpenTelemetry` / `OpenInference` `trace_id` & Golden Trace Replay (`FEAT-003`, `FEAT-005`)** | `sandbox-init` + all 4 dev repos | Propagate W3C / `OpenInference` `trace_id`, `span_id`, and `parent_span_id` across all 4 `FastMCP` `stdio` Supervisor hops, persist to `DuckDB`, and add offline Golden Trace replay verification. | Delivers end-to-end distributed trace correlation and deterministic offline replay across multi-agent neuro-symbolic executions. | Cross-process MCP observability (`W3C TraceContext` / `OpenInference`) and byte-deterministic Golden Trace regression gates. | Verified: Correlated `trace_id` and `parent_span_id` recorded on all 4 hops in `DuckDB` (`orchestration_traces`); `5/5` Golden Trace replays verified offline (`mismatches=0`, `64` offline tests green). |
| **CR-030: `PyRIT`-Style Adversarial Red-Teaming Gate (`FEAT-004`)** | `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops` | Ship `src/sandbox_init/redteam.py` and `scripts/run_redteam_gate.sh` executing a structured multi-domain adversarial corpus across the 4-hop `FastMCP` `stdio` pipeline. | Proves the neuro-symbolic Z3 guardrails block prompt injection, boundary overflow, MFA bypass, skill sneak-in, and split-leg ledger evasion. | Automated AI red-teaming (`PyRIT` taxonomy) coupled with formal SMT counterexample extraction and `DuckDB` audit logging. | Verified: `25/25` adversarial attacks across 5 families blocked (`false_sat_escapes=0`) and persisted to `DuckDB` (`redteam_audits`; `67` offline tests green). |
| **CR-031: End-to-End Business User Acceptance Testing (UAT) Suite (`FEAT-005`)** | `sandbox-init`, `spanskikh` (`docs/PRODUCT_GUIDE.md`) + all 5 repos (`0.10.0` version sync) | Implement `src/sandbox_init/business_uat.py`, `scripts/run_business_uat.sh`, and `tests/test_business_uat.py` codifying executive and operator workflows `UAT-1..UAT-5` from `docs/PRODUCT_GUIDE.md`, and synchronize `pyproject.toml` `0.10.0` across all 5 repos (`CAPA-011`). | Proves every business outcome claimed in `docs/PRODUCT_GUIDE.md` is backed by an executable, trace-correlated UAT test suite prior to `v1.0.0`. | Requirement-to-test traceability bridging executive documentation (`PRODUCT_GUIDE.md`) and multi-agent Z3 verification gates. | Verified: `5/5` Business UAT scenarios (`UAT-1..UAT-5`) green (`product_guide_verified=True`); `169/169` offline cluster tests (`69+36+31+30+3`) and `4/4` `0.10.0` SBOMs green. |

---

## Release `v0.9.1` (Patch Released — 2026-11-23)
- **Primary Business Goal — Hosted CI Runner Compatibility, `pyproject.toml` Version Sync & Backlog-Driven Governance (`BUG-005` / `CAPA-010..012`):** Resolve hosted GitHub Actions Python interpreter resolution failure (`BUG-005`, run `45188880471`) in `sandbox-init/scripts/run_integration.sh`, enforce mandatory `spanskikh/docs/DEFECTS_AND_CAPA.md` registration for every `BUG-XXX` / `CAPA-XXX` (`CAPA-010`), synchronize `[project].version` in `pyproject.toml` across all 4 dev repositories with their release/patch tags (`CAPA-011`), and establish the unified `FEAT-XXX` feature backlog in `docs/DEFECTS_AND_CAPA.md` (`CAPA-012`, seeded with `FEAT-001..FEAT-005` for `v0.10.0`).
- **Defect & CAPA Registry:** [`docs/DEFECTS_AND_CAPA.md`](docs/DEFECTS_AND_CAPA.md) | **Next Refinement (`FEAT-001..005 -> CR-028..031`):** [`docs/releases/v0.10.0-refine.md`](docs/releases/v0.10.0-refine.md)

| Defect / CAPA ID | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **BUG-005 & CAPA-010: Hosted CI Python Fallback & Defect Registry Sync** | `sandbox-init` + `spanskikh` | Resolve `PYTHON_BIN -> .venv/bin/python -> python3 -> python` in `scripts/run_integration.sh`, update `test_run_integration_script_dry_run`, and register `BUG-005` + `CAPA-010` in `docs/DEFECTS_AND_CAPA.md` & `DEVPROCESS.md`. | Restores green hosted GitHub Actions execution without local `.venv` assumptions and prevents unindexed `CHANGELOG`-only defect fixes. | Portable POSIX interpreter resolution across local `.venv` and hosted CI toolcache environments plus SSoT defect registry discipline. | Verified: `sandbox-init` `53` offline tests green (`./scripts/run_logged.sh v091_verify`); `BUG-005` and `CAPA-010` codified in `spanskikh`. |
| **CAPA-011: `pyproject.toml` Package Version Synchronization** | `sandbox-init` (`0.9.1`), `abstract-ops` (`0.9.0`), `interview-ops` (`0.9.0`), `hostel-ops` (`0.9.0`), `spanskikh` | Synchronize `[project].version` in `pyproject.toml` across all 4 dev repos (`0.9.1` in `sandbox-init` + `## [0.9.1]` in `sandbox-init/CHANGELOG.md`; `0.9.0` in `abstract-ops`, `interview-ops`, `hostel-ops`) and codify `CAPA-011` in `DEVPROCESS.md`. | Aligns installed package metadata and `CycloneDX` SBOM root versions with Git release/patch tags. | Release packaging consistency across multi-repo Python clusters and SBOM component metadata. | Verified: `ruff`, `mypy --strict`, and `150` offline dev-repo tests + `3` `spanskikh` profile tests (`153/153`) green. |
| **CAPA-012: Unified Feature Backlog (`FEAT-001..005`) & Refinement Linkage** | `spanskikh` (`docs/DEFECTS_AND_CAPA.md`, `DEVPROCESS.md`, `GEMINI.md`, `docs/releases/v0.10.0-refine.md`) | Establish `## Feature Backlog (FEAT-XXX)` in `docs/DEFECTS_AND_CAPA.md`, seed `FEAT-001..FEAT-005`, and link `CR-028..CR-031` in `docs/releases/v0.10.0-refine.md` explicitly to `FEAT-001..FEAT-005`. | Centralizes all defects (`BUG-XXX`), process rules (`CAPA-XXX`), and feature intake (`FEAT-XXX`) in one SSoT registry driving release refinements. | Closed-loop backlog-to-CR traceability (`FEAT-XXX -> CR-XXX`) across release planning gates. | Verified: `FEAT-001..005` seeded in `docs/DEFECTS_AND_CAPA.md` and cross-linked in `docs/releases/v0.10.0-refine.md`; `test_profile_quality.py` (`3/3`) green. |

---

## Release `v0.9.0` (Released — 2026-11-23)
- **Primary Business Goal — Agentic SDLC Adoption (Zero Copy-Paste):** Introduce `~/projects/GEMINI.md` (context router acting as `SKILL.md`), Antigravity CLI (`agy` v1.5.13, FastMCP-native) as primary coding/verification agent, two-phase plan-then-edit execution (`CAPA-008`), phase prompt/log traceability (`CAPA-009`), and a Human-in-the-Loop Git gate in `DEVPROCESS.md`.
- **Secondary Business Goal — Unified Multi-Agent Product Orchestration & Business Guide:** Connect all 4 repos into a single-command `FastMCP` Supervisor/Worker pipeline (`CR-024..CR-026`) and publish the executive & operator product guide ([`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md)).
- **Retrospective:** [`docs/releases/v0.9.0-retrospective.md`](docs/releases/v0.9.0-retrospective.md) | **Refinement Record:** [`docs/releases/v0.9.0-refine.md`](docs/releases/v0.9.0-refine.md) | **Business Product Guide:** [`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md) | **Next Refinement:** [`docs/releases/v0.10.0-refine.md`](docs/releases/v0.10.0-refine.md)

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-027: Workspace Agent Anchor, `agy` Primary Agent & HITL Gate (`CAPA-008` / `CAPA-009`)** | `spanskikh` (`3e8ec74`, `6b5f2a6`, `7dfa24e`) + `~/projects/` | Track `spanskikh/GEMINI.md` (symlinked at `~/projects/GEMINI.md` & `AGENTS.md`), update `DEVPROCESS.md` with `agy` v1.5.13 two-phase plan-then-edit gate (`CAPA-008`), prompt/log archival (`CAPA-009`), HITL Git gate, and author `docs/PRODUCT_GUIDE.md`. | Eliminates manual copy-paste bootstrap drift and enforces human-supervised, forensically auditable agentic execution across all 5 repos. | Hierarchical rule-anchor architecture (`GEMINI.md` / `AGENTS.md` -> SSoT `DEVPROCESS.md`), two-phase `--mode plan` / `--mode accept-edits` gating, and least-privilege HITL permission boundaries. | Verified (`3e8ec74`, `6b5f2a6`, `7dfa24e`): `spanskikh/GEMINI.md` + `DEVPROCESS.md` + `CAPA-008..009` + `docs/PRODUCT_GUIDE.md` published; `logs/v0.9.0-cr027-readiness.log` & `v0.9.0-closeout-verify.log` (`3/3` passed) recorded. |
| **CR-024: Topology-Aware Integration Runner** | `sandbox-init` (`38152d6`) | Host/Docker topology-aware integration runner (`src/sandbox_init/topology.py`, `scripts/run_integration.sh`) handling `127.0.0.1` vs container DSN/URL and `AUDIT_DB_PATH` overrides automatically. | Removes manual environment override friction when running live `hippo <-> rhino` verification suites. | Environment-agnostic integration harness design bridging container and host network topologies. | Verified (`38152d6`): `40` offline + `3/3` live `hippo <-> rhino` integration tests green (`logs/v0.9.0-cr024-{plan,edit}.log`, `20261123-131220_cr024_integration_sandbox_init.log`); `ruff` & `mypy --strict` `0` errors. |
| **CR-025: Cross-Repo `FastMCP` `stdio` Supervisor/Worker Orchestrator** | `sandbox-init` (`126e79b`) + all 4 dev repos | End-to-end single-command `FastMCP` `stdio` Supervisor/Worker chain (`src/sandbox_init/orchestrator.py`, `scripts/run_supervisor_chain.sh`: `sandbox-init` -> `abstract-ops` -> `interview-ops` -> `hostel-ops`). | Delivers unified multi-agent product orchestration over verified neuro-symbolic MCP tool boundaries. | Multi-agent `FastMCP` `stdio` composition with deterministic Z3 gating at every inter-agent hop and 12-tool namespace disjointness. | Verified (`126e79b`): `5/5` scenarios (`1` full 4-hop `SAT` + `4` per-hop `UNSAT` short-circuit proofs) and `48` offline tests green (`spanskikh/logs/v0.9.0-cr025-plan.log`, `20261123-133950_cr025_supervisor_chain.log`). |
| **CR-026: Shared `CycloneDX` PEP 610 `file://` Sanitizer CLI** | `sandbox-init` (`918a33f`), `abstract-ops` (`48c6354`), `interview-ops` (`ae42506`), `hostel-ops` (`0c13479`) | Extract shared `CycloneDX` PEP 610 `file://` `externalReferences` sanitizer CLI (`src/sandbox_init/sbom.py`, `scripts/sanitize_sbom.sh`, `CAPA-007`) reused across all 4 repos' CI pipelines and tests. | Centralizes supply-chain SBOM path hygiene and eliminates duplicated sanitizer logic across 4 repos. | Reusable supply-chain provenance sanitization tooling enforcing deterministic, runner-agnostic SBOMs with single-repo CI fallback. | Verified (`918a33f`, `48c6354`, `ae42506`, `0c13479`): `4/4` cluster SBOMs sanitized (`verified=True`, `0` `file://` or host-path leaks) and `150` offline tests green across 4 dev repos (`53 + 36 + 31 + 30`). |

---

## Release `v0.8.0` (Released — 2026-11-23)
- **Business Goal:** Enforce cross-cluster Z3 RAM allocation invariants (`hippo` 24 GiB / `rhino` 16 GiB), 12-tool FastMCP namespace disjointness, deterministic `CycloneDX` SBOM reproducibility, and live end-to-end `Ollama` + `rhino` PostgreSQL sign-off (`139/139` tests green).
- **Retrospective:** [`docs/releases/v0.8.0-retrospective.md`](docs/releases/v0.8.0-retrospective.md) | **Refinement Record:** [`docs/releases/v0.9.0-refine.md`](docs/releases/v0.9.0-refine.md)

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-022: Cross-Cluster Z3 Resource Contract & `CycloneDX` SBOM Gate** | All 4 dev repos | Add `tests/test_sbom_and_contracts.py` proving joint `hippo`/`rhino` Z3 RAM budget (`SAT`/`UNSAT`), 12-tool FastMCP namespace disjointness, and two-run `CycloneDX` SBOM determinism + path hygiene in CI. | Prevents cross-service memory contention, MCP tool name collisions, and non-reproducible or path-leaking SBOM artifacts. | Cluster-level SMT composition over multi-node resource contracts and deterministic supply-chain provenance. | `test_sbom_and_contracts.py` and `.github/workflows/ci.yml` SBOM gate green across all 4 repos. |
| **CR-023: Live Integration & Grammar-Constrained Rubric Sign-Off (`BUG-003` / `CAPA-006`)** | All 5 repos | Upgrade `_judge_doc_with_ollama` to `DocRubricScore.model_json_schema()` grammar decoding (`temperature=0.0`, `timeout=180.0`) and execute full `@pytest.mark.integration` sign-off against `hippo` Ollama and `rhino` PostgreSQL. | Eliminates stochastic schema drift in LLM-as-a-Judge evaluation and verifies live two-node execution end-to-end. | Grammar-constrained decoding (`llama.cpp` JSON Schema) enforcing Pydantic invariants at token sampling time. | `131` offline + `8` live integration tests (`139/139`) green; `v0.8.0` tagged across all 5 repos. |

---

## Release `v0.7.0` (Released — 2026-11-23)
- **Business Goal:** Standardize engineering competence, stack, process, and QA metrics documentation (`docs/ENGINEERING_PROFILE.md`) across all four cluster repositories and establish a unified root GitHub profile showcase (`spanskikh/spanskikh`) with live CI badges and architecture topology.
- **Refinement Record:** [`docs/releases/v0.7.0-refine.md`](docs/releases/v0.7.0-refine.md)

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-017: Standardized 5-Section Engineering Profile Dossier** | All 4 repositories | Author `docs/ENGINEERING_PROFILE.md` with 5 mandatory competence/QA sections, link from `README.md`, and enforce via `tests/test_docs_quality.py`. | Provides technical interviewers and architects a uniform, auditable specification of theories, libraries, environment, processes, and empirical QA metrics per repository. | Standardized architectural dossier modeling and automated section/link invariant enforcement. | `docs/ENGINEERING_PROFILE.md` present with all 5 mandatory headings; `test_docs_quality.py` and `test_release_hygiene.py` green across all 4 repos. |
| **CR-018: Root GitHub Profile Showcase (`spanskikh/spanskikh`)** | `spanskikh/spanskikh` + cluster `v0.7.0` tags | Create root profile repository (`PRIVATE` -> `PUBLIC`) with cluster Mermaid topology, cross-repo comparison matrix linking to `docs/ENGINEERING_PROFILE.md`, and live CI badges. | Unifies the 4-repository neuro-symbolic portfolio behind a single executive entry point with verified links and CI status. | Multi-repository portfolio architecture, automated cross-repo link verification, and private-first public promotion. | `spanskikh/spanskikh` `PUBLIC` with green CI; `v0.7.0` annotated tags pushed across cluster. |
| **CR-019: PTY Paste Cap & `DEVPROCESS.md` Governance (`CAPA-003`)** | All 5 repos | Codify `CAPA-003` in `docs/DEFECTS_AND_CAPA.md`, add `<= 1.5 KiB` / `<= 35 lines` PTY paste & `logs/` caps to `DEVPROCESS.md`, and enforce in `test_docs_quality.py`. | Eliminates interactive terminal paste truncation and stdout log flooding. | Closed-loop CAPA process governance backed by automated tests. | `CAPA-003` logged; `DEVPROCESS.md` updated across all 5 repos; tests green. |
| **CR-020: Consolidate Cluster Governance Docs into `spanskikh/spanskikh` (`CAPA-004`)** | All 5 repos | Move `DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, and `docs/releases/*` to `spanskikh/spanskikh`; remove copies from dev repos and enforce `CLUSTER_DOC_DUPLICATE`. | Eliminates multi-repo governance doc duplication and whitespace drift. | Single Source of Truth architecture with automated anti-duplication gates. | Canonical docs live in `spanskikh/spanskikh`; dev repos link to hub; CI green. |
| **CR-021: Fix `BUG-002` Full-Tree Markdown Scan & `CLUSTER_DOC_DUPLICATE` Gate (`CAPA-005`)** | All 5 repos | Log `BUG-002` & `CAPA-005`, scan all `*.md` recursively in `test_docs_quality.py`, and add `cyrillic_in_subdoc` & `cluster_doc_duplicate` counterexamples. | Closes blind spot where sub-documents bypassed English-only and SSoT invariants. | Meta-testing (`Who tests the tests?`): regression counterexamples prove the doc auditor catches sub-doc drift. | `BUG-002` fixed; `cyrillic_in_subdoc` & `cluster_doc_duplicate` pass; CI green. |

---

## Release `v0.6.0` (Released — 2026-11-22)
- **Business Goal:** Prepare and promote all four neuro-symbolic cluster repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`) to public portfolio status on GitHub with zero secret/PII leakage, verified `CycloneDX` SBOM generation, up-to-date showcase metrics, and green GitHub Actions CI pipelines.
- **Refinement Record:** [`docs/releases/v0.6.0-refine.md`](docs/releases/v0.6.0-refine.md)

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-014: Pre-Public Secret, PII & Hygiene Audit Gate** | All 4 repositories | Automated repository hygiene and secret/PII scanner (`tests/test_release_hygiene.py`) + staged CI / `publish_to_github.sh` verification. | Eliminates risk of leaking PII, real credentials, or local host paths when flipping repositories to public. | Automated release-readiness gating, secret/PII hygiene checks, and supply-chain hardening. | `tests/test_release_hygiene.py` green across all tracked files; `docs/ci/ci.yml` validated. |
| **CR-015: Public Portfolio Landing & Metrics Synchronization** | All 4 repositories | Update `README.md` and `docs/ARCHITECTURE.md` with verified `v0.5.0` metrics, diagrams, and quickstart commands. | Ensures reviewers immediately see empirical QA proofs (`Recall@3`, `MRR`, `0` false `SAT`, MCP `stdio`) on every landing page. | Aligns Level-1 (`README.md`) and Level-2 (`docs/ARCHITECTURE.md`) technical documentation with telemetry. | `test_docs_quality.py` (offline + live `Ollama` rubric `>= 4/5`) green across all 4 repositories. |
| **CR-016: Public GitHub Promotion & CycloneDX SBOM CI Activation** | All 4 repositories | Promote `docs/ci/ci.yml -> .github/workflows/ci.yml` via `scripts/publish_to_github.sh`, switch to `public`, and verify green CI + SBOM artifact. | Completes public release delivery with live CI verification and `CycloneDX` SBOM transparency. | Operationalizes private-to-public promotion workflows and automated `CycloneDX` SBOM generation. | All 4 repos `public` on GitHub; GitHub Actions green with `cyclonedx-sbom` artifact uploaded. |

---

## Release `v0.5.0` (Released — 2026-11-22)
- **Business Goal:** Prove end-to-end protocol reliability, retrieval precision, and adversarial resilience of the neuro-symbolic agentic cluster under automated, reproducible QA harnesses—demonstrating production-grade AI Quality Assurance readiness without cloud dependencies.
- **Refinement Record:** [`docs/releases/v0.5.0-refine.md`](docs/releases/v0.5.0-refine.md)

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-010: FastMCP `stdio` Contract & Z3 Rejection Harness** | `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops` | Automated JSON-RPC / `stdio` contract tests invoking all exposed `FastMCP` tools via official MCP client sessions (`SAT` happy-path + `UNSAT` rejection). | Guarantees agent-facing MCP tool boundaries never leak malformed payloads or bypass Z3 invariant gates. | Protocol-level testing of Model Context Protocol (`FastMCP`) servers and error-contract verification. | Verified: `tests/test_mcp_contracts.py` green across 100% of MCP tools (`SAT` + `UNSAT` + Pydantic validation rejection). |
| **CR-011: Hybrid RRF Benchmark & Recall@K / MRR Gate** | `interview-ops` (+ `sandbox-init` DuckDB telemetry) | Golden Dataset (16 queries against 12 SSOT records) measuring `Recall@3`, `MRR`, and p95 latency across `pgvector`, `tsvector`, and `RRF (k=60)`, logged to `DuckDB`. | Quantifies anti-hallucination retrieval quality with objective IR metrics before LLM synthesis. | Information Retrieval evaluation (`Recall@K`, `MRR`) and hybrid search trade-offs over SSH-tunneled `PostgreSQL + pgvector`. | Verified: `Recall@3 = 0.9375` (`>= 0.90`), `MRR = 1.0000` (`>= 0.85`), p95 `72.22 ms` (`< 150 ms`) on live `hippo <-> rhino`; persisted to `DuckDB`. |
| **CR-012: Adversarial Policy Fuzzing & CEGIS Convergence Gate** | `abstract-ops` | Property-based and adversarial spec generator (`Hypothesis` + 60 synthetic edge cases) benchmarking CEGIS repair convergence. | Proves the formal policy auditor catches 100% of subtle security/logic flaws within bounded CPU budgets. | Neuro-symbolic CEGIS convergence guarantees and adversarial robustness testing (`ISO/IEC 24029`). | Verified: `0` false `SAT` across `60` adversarial + `120` Hypothesis specs; CEGIS converges in `2` iterations (`<= 3`). |
| **CR-013: Normative Dev Process & CAPA-002 Standard** | All 4 repositories | Codify `DEVPROCESS.md` (zero-orphan CR traceability, Scrum gates, English-only Git policy, `.venv/bin/` & shell rules) linked to `CAPA-002`. | Prevents cross-session context drift and unverified schema guesswork across multi-repo AI development. | Establishes repeatable SDLC governance and human-AI collaboration protocols for senior QA/Architect review. | Verified: `DEVPROCESS.md` + `CAPA-002` published; `test_docs_quality.py` (`LANGUAGE_DRIFT_CYRILLIC`) green across all 4 repos. |

---

## Release `v0.4.0` (Released — 2026-11-22)
- **Business Goal:** Establish forensic engineering auditability, reproducible execution logging, and structured post-release retrospectives so every verification claim is backed by timestamped artifacts.
- **Retrospective:** [`docs/releases/v0.4.0-retrospective.md`](docs/releases/v0.4.0-retrospective.md)

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-009: Dev-Process Auditability & Release Retrospectives** | All 4 repositories | POSIX `scripts/run_logged.sh` wrapper (`.stdout`, `.stderr`, `.log` + ISO-8601 timestamps), `docs/dev-log/` artifacts, and release retrospective gate. | Eliminates unlogged test runs and preserves full engineering decision history for technical due diligence. | Reproducible test harness instrumentation and automated documentation-as-code governance. | `test_run_logged.py` + 8th mutation counterexample (`missing_retrospective_section`) green. |

---

## Release `v0.3.0` (Released — 2026-11-22)
- **Business Goal:** Eliminate stateful database race conditions, schema drift defects, and documentation quality gaps across all cluster repositories.
- **Retrospective:** [`docs/releases/v0.3.0-retrospective.md`](docs/releases/v0.3.0-retrospective.md)

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-005 & CR-006: Live Cluster Smoke & `CHANGELOG` Traceability** | All 4 repositories | Live `hippo <-> rhino` integration smoke tests and structured `CHANGELOG.md` with CR-to-risk traceability. | Proves real cross-node operational readiness and transparent change management. | Live infrastructure verification (`SSH` tunnel, `Ollama`, `DuckDB`, `PostgreSQL`). | `@pytest.mark.integration` smoke tests green; `CHANGELOG.md` validated. |
| **CR-007 & BUG-001 / CAPA-001: Concurrent Booking Race & Idempotent DDL** | `hostel-ops`, `sandbox-init` | Barrier-synchronized `asyncio` concurrency race test (`btree_gist`), idempotent `pg_constraint` migration, and CAPA defect registry. | Prevents double-booking TOCTOU races and silent DDL drift on stateful databases. | Storage-engine `EXCLUDE USING gist` invariants and formal CAPA root-cause closure. | `23P01` `ExclusionViolation` verified live on `rhino`; `DEFECTS_AND_CAPA.md` published. |
| **CR-008: Architecture Docs & Mutation-Tested Quality Gate** | All 4 repositories | Level-2 `docs/ARCHITECTURE.md` across all repos + `tests/test_docs_quality.py` with 7 seeded mutation counterexamples and live Ollama rubric. | Ensures interview-ready architectural clarity with zero broken links, placeholders, or hollow claims. | Mutation testing of test oracles and hybrid deterministic + LLM-as-a-Judge doc auditing. | 100% of seeded defects rejected; live Ollama rubric `>= 4/5`. |

---

## Release `v0.2.0` (Released — 2026-11-22)
- **Business Goal:** Harden symbolic invariants against subtle semantic bypasses (free-text skill sneak-in, shadowed rules, dirty-room transitions) and add live RAM telemetry.

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-001: Node RAM Telemetry Collector** | `sandbox-init` | `/proc/meminfo` headroom telemetry collector persisted to `DuckDB` with `Hypothesis` property tests. | Prevents OOM crashes during local CPU LLM inference on `hippo` (`24 GiB` RAM). | Deterministic resource telemetry and property-based invariant verification. | `test_telemetry.py` green; headroom `>= 4 GiB` verified. |
| **CR-002: Rule Subsumption & Shadowing Detector** | `abstract-ops` | Z3 formal proof (`UNSAT(e2 and not e1)`) detecting shadowed/redundant policy rules. | Eliminates dead or masked compliance rules in underwriting and RBAC policies. | Symbolic subsumption checking in SMT solvers over continuous numeric bounds. | `test_detects_shadowed_redundant_rule` green. |
| **CR-003: Free-Text Bullet Entity & Year Guard** | `interview-ops` | Deterministic lexical extractor scanning `bullet_text` for unverified skills and years inside Z3 gate. | Blocks "skill sneak-in" hallucinations in generated CV bullets. | Neuro-symbolic lexical grounding bridging unstructured text and SMT constraints. | `test_bullet_entity_guard.py` green. |
| **CR-004: Anti-Overbooking & Housekeeping State Machine** | `hostel-ops` | Z3 + `btree_gist` disjoint stay intervals and `CLEAN -> DIRTY -> CLEAN` housekeeping transitions. | Guarantees zero overbooking and prevents check-ins into uncleaned rooms. | Formal state-machine invariants coupled with relational range exclusion constraints. | `test_db_gist_and_housekeeping.py` green. |

---

## Release `v0.1.0` (Released — 2026-11-22)
- **Business Goal:** Establish a zero-cloud-cost, two-node neuro-symbolic verification baseline (`hippo` + `rhino`) with Z3 SMT solvers, Pydantic v2 contracts, and FastMCP `stdio` interfaces.

| CR # & Short Name | Repository | Short Task Description | Contribution to Release Business Goal | Architecture Learning Value | Formal Invariant / DoD |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **CR-000: Cluster & Domain Baseline** | All 4 repositories | Core Z3 verifiers, CEGIS loops, hybrid RRF search, triple-entry ledger, and `FastMCP` `stdio` servers. | Delivers working end-to-end neuro-symbolic prototypes across infrastructure, policy, RAG, and OLTP domains. | Separation of stochastic LLM generation from deterministic SMT proof verification. | `ruff`, `mypy --strict`, and unit `pytest` suites green across all 4 repos. |

```

---
### File: `scripts/run_logged.sh`
```sh
#!/usr/bin/env bash
set -uo pipefail

if [ $# -lt 3 ] || [ "$2" != "--" ]; then
  echo "Usage: $0 <task_name> -- <command...>" >&2
  exit 2
fi

TASK_NAME="$1"
shift 2

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="${ROOT_DIR}/logs"
mkdir -p "${LOG_DIR}"

STAMP="$(date +%Y%m%d-%H%M%S)"
PREFIX="${LOG_DIR}/${STAMP}_${TASK_NAME}"
OUT_FILE="${PREFIX}.stdout"
ERR_FILE="${PREFIX}.stderr"
ALL_FILE="${PREFIX}.log"

START_ISO="$(date -Iseconds)"
START_EPOCH="$(date +%s)"

{
  echo "=== RUN START: ${START_ISO} | TASK: ${TASK_NAME} ==="
  echo "CMD: $*"
} | tee -a "${ALL_FILE}"

set +e
"$@" \
  > >(tee -a "${OUT_FILE}" "${ALL_FILE}") \
  2> >(tee -a "${ERR_FILE}" "${ALL_FILE}" >&2)
EXIT_CODE=$?
set -e

# Allow process substitution tee buffers to flush cleanly
sleep 0.05

END_ISO="$(date -Iseconds)"
END_EPOCH="$(date +%s)"
DURATION="$((END_EPOCH - START_EPOCH))"

{
  echo "=== RUN END: ${END_ISO} | DURATION: ${DURATION}s | EXIT_CODE: ${EXIT_CODE} ==="
  echo "ARTIFACTS: ${OUT_FILE} | ${ERR_FILE} | ${ALL_FILE}"
} | tee -a "${ALL_FILE}"

exit "${EXIT_CODE}"

```

---
### File: `tests/test_profile_quality.py`
```py
from __future__ import annotations

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLUSTER_REPOS = ("sandbox-init", "abstract-ops", "interview-ops", "hostel-ops")
SKIP_DIRS = frozenset(
    {
        ".git",
        ".venv",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        "__pycache__",
        "audits",
        "logs",
    }
)
SCAN_SUFFIXES = frozenset({".md", ".py", ".toml", ".yml", ".yaml", ".sh"})
CHANGELOG_HEADER_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.MULTILINE)
LOCAL_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)\)")

FORBIDDEN_PATTERNS = (
    re.compile(r"[\u0400-\u04FF]"),
    re.compile(r"\bTODO\b"),
    re.compile(r"\bTBD\b"),
    re.compile(r"\bFIXME\b"),
    re.compile(r"/" + "home/" + r"[a-zA-Z0-9._-]+/"),
    re.compile(r"/" + "Users/" + r"[a-zA-Z0-9._-]+/"),
    re.compile(r"ghp_" + r"[A-Za-z0-9]{20,}"),
    re.compile(r"sk-" + r"[A-Za-z0-9]{20,}"),
)


def _iter_repo_files() -> list[Path]:
    found: list[Path] = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(ROOT).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        if path.suffix in SCAN_SUFFIXES:
            found.append(path)
    return found


def test_tracked_markdown_and_code_hygiene() -> None:
    required_files = [
        ROOT / "README.md",
        ROOT / "DEVPROCESS.md",
        ROOT / "RELEASES.md",
        ROOT / "CHANGELOG.md",
        ROOT / "GEMINI.md",
        ROOT / "docs/ARCHITECTURE.md",
        ROOT / "docs/DEFECTS_AND_CAPA.md",
        ROOT / "docs/PRODUCT_GUIDE.md",
        ROOT / "pyproject.toml",
        ROOT / "docs/ci/ci.yml",
        ROOT / "scripts/run_logged.sh",
        ROOT / "tests/test_profile_quality.py",
        *sorted((ROOT / "docs/releases").glob("*.md")),
    ]
    for path in required_files:
        assert path.is_file(), f"Missing required file: {path}"

    scanned = _iter_repo_files()
    assert len(scanned) >= len(required_files)
    for path in scanned:
        content = path.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATTERNS:
            assert not pat.search(content), f"Forbidden {pat.pattern} in {path}"


def test_canonical_cluster_governance_invariants() -> None:
    devp = (ROOT / "DEVPROCESS.md").read_text(encoding="utf-8")
    for tok in ("PTY Paste", "1.5 KiB", "logs/", "CAPA-014", "Phase B"):
        assert tok in devp, f"DEVPROCESS.md missing token: {tok}"

    capa = (ROOT / "docs/DEFECTS_AND_CAPA.md").read_text(encoding="utf-8")
    for tok in (
        "BUG-001",
        "BUG-005",
        "BUG-006",
        "BUG-007",
        "BUG-008",
        "BUG-009",
        "CAPA-001",
        "CAPA-002",
        "CAPA-003",
        "CAPA-004",
        "CAPA-008",
        "CAPA-009",
        "CAPA-010",
        "CAPA-011",
        "CAPA-012",
        "CAPA-014",
        "FEAT-001",
        "FEAT-005",
        "FEAT-006",
        "FEAT-008",
        "FEAT-011",
        "RESOLVED / VERIFIED (`v0.10.1`)",
    ):
        assert tok in capa, f"DEFECTS_AND_CAPA.md missing {tok}"

    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    versions = CHANGELOG_HEADER_RE.findall(changelog)
    assert versions, "CHANGELOG.md missing version headers"
    assert len(versions) == len(set(versions)), (
        f"Duplicate CHANGELOG.md headers: {versions}"
    )

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    pkg_ver = str(pyproject["project"]["version"])
    assert pkg_ver == "0.10.1"
    assert f"## [{pkg_ver}]" in changelog
    for doc_name in ("README.md", "RELEASES.md", "docs/ARCHITECTURE.md"):
        doc_text = (ROOT / doc_name).read_text(encoding="utf-8")
        assert f"v{pkg_ver}" in doc_text, f"{doc_name} missing v{pkg_ver}"

    for retro_name in ("v0.7.0-retrospective.md", "v0.10.0-retrospective.md"):
        retro = (ROOT / "docs/releases" / retro_name).read_text(encoding="utf-8")
        for sec in (
            "## Lessons Learned",
            "## Rejected Ideas",
            "## Unlucky Probe-Runs",
            "## Release Chat Digest",
        ):
            assert sec in retro, f"{retro_name} missing {sec}"

    for refine_name in ("v0.8.0-refine.md", "v0.10.0-refine.md", "v1.0.0-refine.md"):
        refine = (ROOT / "docs/releases" / refine_name).read_text(encoding="utf-8")
        assert "## Next-Session Bootstrap Prompt" in refine


def test_readme_cluster_links_and_mermaid() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert readme.count("```mermaid") == 1
    assert readme.count("```") % 2 == 0
    assert "flowchart TB" in readme
    for repo in CLUSTER_REPOS:
        assert f"https://github.com/spanskikh/{repo}" in readme
        assert (
            f"https://github.com/spanskikh/{repo}/blob/main/docs/ENGINEERING_PROFILE.md"
            in readme
        )
        assert (
            f"https://github.com/spanskikh/{repo}/blob/main/docs/ARCHITECTURE.md"
            in readme
        )

    for md_path in (
        ROOT / "README.md",
        ROOT / "RELEASES.md",
        ROOT / "docs/ARCHITECTURE.md",
        ROOT / "docs/PRODUCT_GUIDE.md",
    ):
        text = md_path.read_text(encoding="utf-8")
        for target in LOCAL_LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md_path.parent / target).resolve()
            assert resolved.exists(), f"Broken link {target} in {md_path.name}"

```
