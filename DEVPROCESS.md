# Engineering & AI-Assisted Development Process (`DEVPROCESS.md`)

**Status:** **Frozen `v1.0.0` Agentic SDLC Baseline (`FEAT-006` / `CR-032`).**

Normative standard governing release lifecycle, traceability, document roles, quality gates, regulatory compliance evidence ([`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md)), and human-AI collaboration across `spanskikh/spanskikh` (Single Source of Truth) and the 7 product repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `telemetry-ops`, and `fin-ops` — `8` cluster repositories total, `32` disjoint product + `3` governance `FastMCP` `stdio` tools).

---

## 1. Traceability & Zero-Orphan Artifact Rule
- **Mandatory Change Request (`CR-XXX`) & Backlog-Driven Refinement (`FEAT-XXX`, `CAPA-012`):** No code, test, or process document may enter `main` without an assigned `CR-XXX` registered in `RELEASES.md` and `docs/releases/vX.Y.Z-refine.md`. New product and SDLC feature requests are first logged as `FEAT-XXX` entries in the unified cluster backlog inside `spanskikh/docs/BACKLOG.md` (alongside `BUG-XXX` and `CAPA-XXX`); each release refinement (`docs/releases/vX.Y.Z-refine.md`) pulls candidate `FEAT-XXX` items from that backlog and decomposes them into formal `CR-XXX` specifications.
- **Defect & CAPA Registry Rule (`BUG-XXX` / `CAPA-XXX`, `CAPA-010`):** Any discovered defect or recurring process failure halts new feature work until root cause, regression test, and cross-repo preventive rule are logged in `spanskikh/docs/BACKLOG.md`. Every discovered `BUG-XXX` and `CAPA-XXX` must be registered in `spanskikh/docs/BACKLOG.md` before committing or closing out a release/patch (never in a repository `CHANGELOG.md` alone), and all shell wrappers must resolve `PYTHON_BIN -> .venv/bin/python -> python3 -> python` for hosted CI runner compatibility.
- **Package Version Synchronization (`pyproject.toml`, `CAPA-011`) & Mandatory CR Minor Bump Standard (`CAPA-025`):** Closing any Change Request (`CR-XXX`) MUST increment the SemVer minor version (`X.Y.Z -> X.(Y+1).0`) on every repository modified in that CR (unless explicitly escalated to a major release `N.0.0` under `CAPA-024`), synchronized atomically before the HITL Git Gate across all **6 canonical surfaces**:
  1. `<repo>/pyproject.toml` (`[project].version`)
  2. `<repo>/src/<pkg>/__init__.py` (`__version__`, where present)
  3. `<repo>/CHANGELOG.md` (top SemVer release header `## [X.(Y+1).0]`)
  4. `spanskikh/cluster_manifest.json` (`repos.<repo>.version`)
  5. `sandbox-init/src/sandbox_init/_fallback_manifest.json` (byte-identical mirror)
  6. `spanskikh/RELEASES.md` (`## Release \`vX.(Y+1).0\`` for hub releases + `CR-XXX` row, followed by HITL annotated Git tag `git -c tag.gpgSign=false tag -a vX.(Y+1).0 -m "Release vX.(Y+1).0: CR-AAA..CR-BBB"`).
  Develop on `feat/cr-XXX-<slug>`, merge via `git merge --no-ff --no-edit`, and verify automated 5-surface parity via `python -m sandbox_init.release_audit --check-manifest` (`MANIFEST_DRIFT`).
- **Upstream Idea Intake (`Google Keep` -> `BACKLOG.md`, `CAPA-012`, `CAPA-023`):** `Google Keep` acts strictly as an ephemeral mobile/desktop whiteboard for raw ideas and never replaces `spanskikh/docs/BACKLOG.md` as the canonical cluster SSoT:
  1. **Intake Label (`Ideas4Backlog`):** Tag every new candidate feature, defect observation, or process improvement captured in `Google Keep` with `Ideas4Backlog`.
  2. **Periodic Triage (`Hat 1 — Architect`):** During backlog grooming or prior to the Release Opening Gate (`Section 2.1`), triage all `Ideas4Backlog` notes against existing `BUG-XXX` / `CAPA-XXX` / `FEAT-XXX` items and `CAPA-019` Clarify-Gate criteria:
     - **Accepted:** Assign the next contiguous ID (`FEAT-XXX`, `CAPA-XXX`, or `BUG-XXX`), record the item in `spanskikh/docs/BACKLOG.md`, replace label `Ideas4Backlog` with `ArchivedIdeas`, and append `Decision: Accepted -> <ID> (YYYY-MM-DD)`.
     - **Rejected / Duplicate:** Omit from `BACKLOG.md`, replace label `Ideas4Backlog` with `ArchivedIdeas`, and append `Decision: Rejected — <concise rationale / duplicate ID> (YYYY-MM-DD)`.
  3. **Traceability Invariant:** No Keep note may carry both `Ideas4Backlog` and `ArchivedIdeas` simultaneously, nor be archived without an explicit `Decision:` footer.

---

## 2. Release Lifecycle & Scrum Gates (`1 Release = 1 Chat Session`)
1. **Opening Gate (`Retro` + `Refine` + `RELEASES.md`):**
   - Author `docs/releases/v{prev}-retrospective.md` with four required sections: `Lessons Learned`, `Rejected Ideas`, `Unlucky Probe-Runs`, and `Release Chat Digest`.
   - Select target `FEAT-XXX` backlog items (and any open `BUG-XXX` / `CAPA-XXX` actions) from `docs/BACKLOG.md` (`CAPA-012`) and author `docs/releases/vX.Y.Z-refine.md` decomposing planned `CR-XXX` items, `FEAT-XXX` links, architectural learning value, and formal `Definition of Done (DoD)`.
   - Register release **Business Goal** and CR contribution rows in `RELEASES.md`.
2. **Execution Gate (`CR-XXX`):**
   - Persist incremental dev-log notes, scripts, or patches in `docs/dev-log/YYYYMMDD-HHMMSS_<cr-id>_<slug>.(md|sh|py|patch)` (with an explicit `# Target: <relative_path>` header for executable scripts/patches).
3. **Verification & Closure Gate:**
   - Execute checks via `./scripts/run_logged.sh <task> -- <cmd>`:
     - Product repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `telemetry-ops`, `fin-ops`): `.venv/bin/ruff check src tests`, `.venv/bin/mypy src tests --strict`, `.venv/bin/pytest -v -m "not integration"` (or `uv run` equivalents in `uv`-locked repos such as `telemetry-ops` and `fin-ops`).
     - SSoT governance hub (`spanskikh`, no `src/`): `.venv/bin/ruff check tests docs/dev-log`, `.venv/bin/mypy --strict tests docs/dev-log`, `.venv/bin/pytest -v`.
   - Verify that every discovered `BUG-XXX` / `CAPA-XXX` is registered in `spanskikh/docs/BACKLOG.md` (`CAPA-010`) and that `[project].version` in `<repo>/pyproject.toml` matches `X.Y.Z` for every modified repository (`CAPA-011`).
   - **Dynamic Inner-Loop Coverage vs. Non-Bypassable Major-Release Full-Regression Gate (`CAPA-024`, `FEAT-032`):** Dynamic risk- and failure-driven test subsets (`python -m sandbox_init.test_planner plan --mode dynamic --budget-ms <ms>`) backed by the manifest Risk Register (`RSK-001..RSK-010`), static Python `ast` impact edges, and read-only `test_telemetry.duckdb` timings/failures are valid during intermediate `(N-1).x.y` CR iterations. Closing the final CR before any major version bump (`(N-1).*.* -> N.0.0`) MUST execute `100%` `tier-3` full-cluster offline regression across all `8` repositories, ingest fresh JUnit XML into `~/projects/tmp/test_telemetry.duckdb` with `0` failures and `test_count >= baseline_test_floor`, and pass `python -m sandbox_init.release_audit --all-repos --check-manifest --require-full-regression --telemetry-db ../tmp/test_telemetry.duckdb` (automatically triggered on pending major version bumps; fail-closed `FULL_REGRESSION_GATE_FAILURE`).
   - **Frozen `v1.0.0` SDLC Conformance, Clean Packaging, Compliance Evidence & Goal-Traceability Gate (`CAPA-015`, `CAPA-016`, `CAPA-018`, `CR-032..CR-034`, `FEAT-012`):** Enforce PEP 517 `[build-system]` and active `.github/workflows/ci.yml` parity (`CAPA-015`), honest cross-repo documentation sync and generic path hygiene (`CAPA-016`), 7-pillar Goal-Traceability & dual-audience readiness across every repository's `README.md` and `docs/ENGINEERING_PROFILE.md` (`CAPA-018` / `FEAT-012`), automated SDLC, compliance-dossier, and goal-traceability verification (`python -m sandbox_init.release_audit --all-repos --target-version X.Y.Z --check-sdlc --require-symlinks --check-compliance-doc --check-goals`), and tamper-evident SHA-256 Release Evidence Bundle verification (`python -m sandbox_init.compliance_pack --verify-bundle <bundle.json>` against [`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md)).
   - **Two-Phase Black-Box Audit Gate & OS-Isolated Zero-Context Audit Runner (`CAPA-014`):** Before tagging/pushing major or hardening releases (`v0.10.x` / `v1.0.0`), execute a two-phase zero-context audit under an OS-isolated account:
     - **Phase A (Discovery Audit):** Generate an isolated audit bundle (`scripts/create-audit-bundle.sh`) for each repository and run a zero-context black-box review to uncover latent logic, concurrency, container, or hygiene defects (`BUG-XXX` / `CAPA-XXX`).
     - **Phase B (Verification Re-Audit):** After patching all discovered defects, regenerate every repository bundle from the patched state and run a second zero-context black-box audit confirming zero regressions and full resolution of all `docs/BACKLOG.md` items, followed by a portfolio-wide black-box audit of `spanskikh/spanskikh` before public push.
     - **OS-Isolated Zero-Context Audit Runner (`sudo -u auditor -H`, `chmod 700`):** To enforce OS-level filesystem isolation with zero developer workspace leakage, run black-box audits under a dedicated `auditor` account authenticated with a separate OAuth principal, with `chmod 700` enforced on **both** the developer's `$HOME` (preventing `auditor` from reading developer workspaces) and `~auditor` (isolating audit staging/outputs). Use `./scripts/run_isolated_audit.sh <repo_name>` (`PAGER=cat`) to validate inputs, verify `0700` modes via `stat`, regenerate the bundle via `scripts/create-audit-bundle.sh`, purge `~auditor/inbox/*` and `~auditor/outbox/*`, stage ONLY that single repository's bundle and prompt read-only (`0400`) in `~auditor/inbox/`, invoke read-only `sudo -u auditor -H` `agy --mode plan --effort <level> --output-format text -p <prompt>`, and save the resulting report to `<repo>/audits/`.
   - Record verified metrics and log artifact paths in `CHANGELOG.md`, tag `vX.Y.Z`, and push `main` + tags.

---

## 3. Language & Document Role Policy
- **Chat vs. Git Language Split:** Interactive chat discussions with AI collaborators may be conducted in Russian or English, but **all Git-tracked files** (code, docstrings, comments, `README.md`, `RELEASES.md`, `CHANGELOG.md`, `DEVPROCESS.md`, `docs/releases/*`, `docs/dev-log/*`) must be written **strictly in English** (enforced by `LANGUAGE_DRIFT_CYRILLIC` in product-repo `tests/test_docs_quality.py` and `scan_hygiene` in hub `tests/test_profile_quality.py`).
- **Public Showcase & 7-Pillar Goal-Traceability Standard (`CAPA-018` / `FEAT-012`):** Public documentation (`README.md`, `docs/ENGINEERING_PROFILE.md`, `RELEASES.md`, `CHANGELOG.md`, `DEVPROCESS.md`, `docs/ARCHITECTURE.md`, `docs/COMPLIANCE_PACK.md`, `docs/BACKLOG.md`, `docs/PRODUCT_GUIDE.md`) must explicitly cover and cross-link all **7 mandatory pillars**:
  1. *Explicit Business & Technical Goals* (problem statement, target persona, and guaranteed formal invariant).
  2. *Implicit Constraints & Non-Claims* (resource/RAM budgets, zero-cost/local-first bounds, and regulatory/safety non-claims).
  3. *Success Criteria* (quantifiable pass/fail exit gates).
  4. *Risks & Concrete Mitigations* (specific failure modes paired with deterministic controls).
  5. *Tests & Metrics* (explicit traceability from risks and criteria to PyTest, Hypothesis, Z3, seeded mutations, and benchmarks).
  6. *External Demo Scenario — Business / Hiring Manager Track* (jargon-free ROI & risk-reduction walkthrough with zero internal `CR-NNN`/`BUG-NNN`/`CAPA-NNN`/`FEAT-NNN` leakage).
  7. *External Demo Scenario — Technical / Systems Architect Track* (deep reproducible CLI/MCP/Docker/Z3/DB walkthrough with executable fenced commands).
  Product repositories enforce deterministic AST/Markdown checks + seeded mutation counterexamples + optional live local `Ollama` rubric (`>= 4/5`) in `tests/test_docs_quality.py` alongside `sandbox_init.release_audit --check-goals`; the `spanskikh` hub enforces pure-function validators (`scan_hygiene`, `validate_changelog`, `validate_registry`, `validate_markdown_structure`, `validate_count_parity`, `validate_compliance_pack`, `validate_sdlc_freeze`, `validate_goal_traceability`) + `42` parametrized seeded mutation counterexamples + shell-script subprocess tests (`84` hub tests total) in `tests/test_profile_quality.py` and `tests/test_run_logged.py`.
- **Code Comments & Docstrings Standard (`CAPA-022`):**
  1. *Structured Why-Only Inline Comments:* Restrict inline Python comments to non-obvious intent using three canonical prefixes: `INVARIANT:` (load-bearing Z3, SQL, concurrency, or security invariants), `NOTE:` (subtle design rationale or ordering assumptions), and `WORKAROUND:` (external runtime/library quirks referencing a tracked `BUG-XXX`/`CAPA-XXX`). Never narrate obvious syntax or control flow.
  2. *Public & `@mcp.tool()` Google-Style Docstrings:* Every public function, class, method, and `@mcp.tool()` handler must include a concise Google-style docstring (`Args:`, `Returns:`, `Raises:` where applicable) describing its contract and failure semantics, keeping every docstring and string literal line `<= 85` characters.
  3. *Zero Dead Code, Visual Banners, or Bare Placeholder Markers:* Commented-out dead code (`ruff ERA001`), decorative ASCII section banners (`# ===== ... =====`), and bare untracked `to-do:` / `fix-me:` placeholder markers are strictly forbidden; track all deferred engineering actions in `spanskikh/docs/BACKLOG.md`.
- **Forensic Audit (`docs/releases/*`, `docs/dev-log/*`):** Versioned in Git for engineering due diligence.
- **Ephemeral Execution Logs (`logs/YYYYMMDD-HHMMSS-<pid>_<task>.{stdout,stderr,log}`):** Gitignored (`logs/`); verified by `tests/test_run_logged.py`.

---

## 4. Tooling, Shell Safety & AI-Collaboration Protocol
- **Workspace Instruction Anchor (`CAPA-008`):** `spanskikh/GEMINI.md` (symlinked at `~/projects/GEMINI.md` and `~/projects/AGENTS.md`) serves as the workspace-wide context router pointing back to `spanskikh/DEVPROCESS.md` as Single Source of Truth (SSoT).
- **Primary Coding & Verification Agent (`CR-027`):** Antigravity CLI (`agy` v1.5.13, FastMCP-native) is the primary coding and verification agent across the cluster. User-level command allow/deny permissions are enforced in `~/.config/antigravity/settings.json`.
- **Workspace Root Launch (`--add-dir ~/projects`, `CAPA-008`):** Always launch `agy` from `~/projects` (or pass `--add-dir ~/projects`) so the agent loads `~/projects/GEMINI.md`, accesses SSoT governance files in `spanskikh/`, and edits target dev repositories without workspace-boundary truncation at child `.git` directories.
- **Two-Phase Plan-Then-Edit Gate (`CAPA-008`) & Prompt/Log Archival (`CAPA-009`):** Every code Change Request (`CR-NNN`) must execute in two logged phases with both phase prompts and log paths (`logs/vX.Y.Z-crNNN-{plan,edit}.log`) archived in the release retrospective (`docs/releases/vX.Y.Z-retrospective.md`) and `docs/dev-log/`:
  1. **Phase 1 — Read-Only Plan & Contract Audit (`--mode plan`):** Inspect `DEVPROCESS.md`, `docs/releases/vX.Y.Z-refine.md`, and target contracts (`models.py`, `contracts.py`, `server.py`, existing tests per `CAPA-002`) without mutating files:
     ```bash
     agy --mode plan --add-dir ~/projects --output-format text -p \
       "Read spanskikh/DEVPROCESS.md, docs/releases/vX.Y.Z-refine.md, and <repo>/{src,tests}. Produce a concise file-by-file plan and verification checklist for CR-NNN without editing files." \
       > logs/vX.Y.Z-crNNN-plan.log 2>&1
     ```
  2. **Phase 2 — Accept-Edits Implementation & Logged Verification (`--mode accept-edits`):** Execute the approved plan, enforce string literals `<= 85` chars, record `docs/dev-log/` artifact, run verification gates via `./scripts/run_logged.sh`, and stop at the HITL Git boundary:
     ```bash
     agy --mode accept-edits --add-dir ~/projects --output-format text -p \
       "Execute approved CR-NNN plan in <repo> under spanskikh/DEVPROCESS.md: implement modules/tests (strings <= 85 chars), add docs/dev-log/ artifact, run ruff/mypy --strict/pytest via ./scripts/run_logged.sh, update CHANGELOG.md, and print git status + git diff --stat (HITL Gate: do NOT run git commit, git tag, or git push)." \
       > logs/vX.Y.Z-crNNN-edit.log 2>&1
     ```
- **Architect Clarify-Gate (Pre-Spec Audit):** Before generating formal specifications (Z3 / SHACL / Pydantic) or transitioning to `SDET`, the `Architect` role must audit raw requirements and issue a `READY` or `NOT READY` verdict across four checks:
  1. *Goal (1 sentence):* Explicit, unambiguous target outcome for the `CR-XXX`.
  2. *Scope (In / Out):* Explicit inclusion and exclusion boundaries.
  3. *Traceable Acceptance Criteria (`AC-01`, `AC-02`, ...):* Falsifiable conditions with stable IDs mapped forward to Z3 invariants and `@pytest.mark.ac("AC-XX")` markers.
  4. *Architecture Critic Check (mandatory for streaming, distributed, or stateful modules):* Verify (a) *Failure modes* (partial failure, retries, duplicate delivery), (b) *Durability* (transactional boundaries; no dual-write without transactional outbox), (c) *Explicit Trade-offs* (e.g., latency vs. batching), (d) *Domain Grounding* (domain invariants over library defaults), and (e) *Operability* (observability spans/metrics and rollback path).
  If checks 1–3 are missing or contradictory, halt immediately under `ESC-01`.
- **HITL Escalation Protocol (`ESCALATION_BRIEF.md`):**
  1. *Pre-Flight Baseline (`T_baseline`):* Before editing files in a `CR-XXX`, record the duration (`s`) of the last green offline test suite (`pytest -m "not integration"`).
  2. *Mandatory Stop-Triggers (`ESC-01..ESC-05`):* Immediately halt code/test generation and emit `ESCALATION_BRIEF.md` at the target repository root (cloned from `spanskikh/docs/templates/ESCALATION_BRIEF.md`) when any trigger fires:
     - `ESC-01` (**UNSAT / Spec Conflict**): Z3 returns `UNSAT` or requirements violate Clarify-Gate checks 1–3 (forbidden: relaxing/deleting Z3 invariants to force `SAT`).
     - `ESC-02` (**Contract Break**): Implementation requires out-of-scope changes to public APIs, DB schemas, or Protobuf definitions (forbidden: silent schema/API mutation).
     - `ESC-03` (**Budget / Perf Breach**): Requires a new external/paid dependency, exceeds node RAM limits (`16/24 GiB`), or offline test runtime exceeds `2.0 * T_baseline` (forbidden: ignoring regressions or adding unapproved dependencies).
     - `ESC-04` (**Deadlock Loop**): **3 consecutive failed auto-fix iterations** on the same test or invariant failure (forbidden: weakening test assertions/oracles to match buggy code).
     - `ESC-05` (**Security / Compliance**): Potential PII/secret/local-path leakage, NAT isolation breach, or EU AI Act / GDPR violation (forbidden: continuing execution or staging unsanitized artifacts).
  3. *Sanitization & Git File-Bus Resolution:* Validate the brief against `EscalationBrief` Pydantic invariants and path/secret regex filters before human push to branch `feat/cr-XXX` (enabling async review via GitHub Mobile App). Once the human fills `## 5. HITL Resolution`, pull/read the directive, execute the resolution (promoting to `docs/adr/` if `Promote to ADR: true`), and remove `ESCALATION_BRIEF.md` prior to merging into `main`.

- **Deferred & Scoped Tools:** `Aider` is deferred. Local `Ollama` is restricted strictly to domain/business features and grammar-constrained LLM-as-a-Judge evaluation (`CAPA-006`: `<PydanticModel>.model_json_schema()`, `temperature=0.0`, `timeout >= 180.0s`).
- **Human-in-the-Loop (HITL) Git Gate (`CAPA-008`):** Agents edit files, run non-mutating git inspection (`git status`, `git diff`, `git log`, `git rev-parse`), and execute verification checks (`ruff`, `mypy --strict`, `pytest` routed to `logs/`). The explicit manual human perimeter covers `git diff` review, `git commit`, `git tag`, `git push`, and final release sign-off (mutating git and destructive shell commands are also denied to agents in `~/.config/antigravity/settings.json`).
- **Commit-Message Traceability Standard (HITL Git Gate, `CAPA-008`):** Every human-authored commit MUST open with a canonical Backlog or Change Request identifier followed by a Conventional Commits header, strictly in English:
  - Format: `<ID>: <type>(<scope>): <summary>`
  - **Atomic IDs (`FEAT-XXX`, `BUG-XXX`, `CAPA-XXX`, `ADR-XXX`):** Use for focused, single-item commits (e.g., `FEAT-030: feat(fin_stream): add tick monotonicity verifier`, `CAPA-025: fix(audit): enforce six-surface version parity`, `BUG-012: fix(ledger): guard clean-state transition`).
  - **Change Request IDs (`CR-XXX`):** Use for broad multi-item, cross-repository, or release-closure commits (e.g., `CR-054: chore(manifest): onboard fin-ops and sync 32 cluster tools`).
- **Hat-Skip Justification Rule (`CAPA-008`):** Isolated role hats (`Architect` -> `SDET` -> `Implementer`) MUST NOT be skipped silently; any step may skip a hat only by stating the explicit reason upfront (for example, docs-only change with no behavioral surface, or read-only inspection already completed in the same turn).
- **FastMCP `stdio` Conventions (`agy mcp`):** Register and inspect local `FastMCP` `stdio` servers via `agy mcp add|list|enable|disable|remove` (global config `~/.gemini/config/mcp_config.json`; flags precede `<name>`). `stdio` servers must never pollute `stdout` with non-JSON-RPC logs; route diagnostics to `stderr` or `logs/`. Preserve cluster-wide `32` product + `3` governance tool namespace disjointness across all `7` product servers (`cluster_manifest.json`) and `spanskikh-governance`.
- **Local Toolchain, Cloud SDLC Disclosure & Workspace Scratchpad:** Always use `.venv/bin/ruff`, `.venv/bin/mypy --strict`, and `.venv/bin/pytest` inside each repository; runtime product code and local test suites never call paid cloud LLM APIs. **Cloud SDLC/Audit & GDPR Scope Disclosure:** During software development and `CAPA-014` black-box audits, the developer/auditor invokes the external cloud-backed Antigravity CLI (`agy`) over OAuth on repository source/bundles; full GDPR/BDSG operational compliance workflows (DPIA, retention, erasure) are outside library scope. Place temporary helper scripts in `~/projects/tmp/` rather than system `/tmp`.
- **Interactive Shell Hygiene:** Never paste `set -e` into multi-line interactive `bash` commands (use `|| break` in loops). Keep `core.pager = "less -FRX"`, `GIT_PAGER=cat`, and `GH_PAGER=cat` (`gh config set pager cat`).
- **Zero-Guesswork Contract Rule:** Never guess Pydantic field names or `@mcp.tool()` signatures; inspect `models.py` and `server.py` first before writing tests.
- **Compact Exchange Protocol:** Deliver new modules/tests as clean code blocks with `Target: <relative_path>` headers rather than giant shell heredocs, and paste only compact 5–10 line summaries from `logs/*.log` into chat.
- **PTY Paste & Indentation Safety (`<= 35 lines / <= 1.5 KiB`):** Never paste multi-line blocks exceeding 35 lines or 1.5 KiB into an interactive terminal; split payloads into atomic chunks <= 1.5 KiB.
- **Log Routing & Summary Cap (`<= 15 lines`):** Route all linter, `mypy`, and `pytest` outputs into `logs/YYYYMMDD-HHMMSS-<pid>_<task>.log` via `./scripts/run_logged.sh` (deterministic FIFO/PID `wait`, zero `/tmp` usage); print at most 15 tail lines per stream to stdout/stderr (configurable via `RUN_LOGGED_MAX_LINES`).
- **SBOM & Path Hygiene (`CAPA-007`):** Strip PEP 610 local `file://` `externalReferences` from `CycloneDX` SBOM outputs before asserting path hygiene or publishing artifacts. Zero hardcoded `/home/<user>/` paths in tracked files or generated artifacts.

---

## 5. Two-Track Agentic Roadmap (Track A & Track B)
- **Track A — Agentic SDLC (How We Build & Verify):**
  - `v0.9.0`: Workspace instruction anchor `~/projects/GEMINI.md` (+ `AGENTS.md` symlink), `agy` v1.5.13 (`FastMCP`-native) as primary agent (`Aider` deferred; `Ollama` restricted to domain/business features), and HITL Git gate enforced via `DEVPROCESS.md` and `~/.config/antigravity/settings.json`.
  - `v0.10.0`: Autonomous pre-release audit checks (Python string literals `<= 85` chars, path hygiene, SBOM drift, `RELEASES.md` sync) and minimal-counterexample drafting for `docs/BACKLOG.md`.
  - `v0.10.1` / `v0.10.2`: Two-Phase Black-Box Audit Gate (`CAPA-014`), clean-slate PEP 517 / non-root Docker / CI parity (`CAPA-015`), and cross-repo doc sync & generic path-hygiene enforcement (`CAPA-016`).
  - `v1.0.0`: Frozen, auditable human-supervised agentic SDLC template (`FEAT-006` / `CR-032`: `--check-sdlc`, `--require-symlinks`, `--check-compliance-doc`) and 7-pillar Goal-Traceability & dual-audience readiness gate (`FEAT-012` / `CAPA-018`: `--check-goals`).
- **Track B — Product Agentic Architecture (What the Cluster Ships):**
  - `v0.9.0` (Last Feature Release): `CR-024` (topology-aware integration runner), `CR-025` (`FastMCP` Supervisor/Worker chain across all 4 dev repos), `CR-026` (shared `CycloneDX` PEP 610 `file://` sanitizer CLI).
  - `v0.10.0` (Harden & Observability): Cross-agent `OpenTelemetry`/`OpenInference` `trace_id`, deterministic adversarial payload regression gate (`CR-030`), and Golden Trace replay.
  - `v0.10.1` / `v0.10.2` (Black-Box Remediation & Standalone Onboarding): `FEAT-011` standalone containers/offline demos and `BUG-006..014` formal verifier / concurrency / packaging fixes.
  - `v1.0.0` (Compliance Pack & 6-Repository Cluster Freeze): Active SHA-256 Integrity-Hashed Release Evidence Bundle (`python -m sandbox_init.compliance_pack --verify-bundle`; optional external GPG/Sigstore signing remains a manual human release step), formal regulatory mapping dossier ([`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md): **EU AI Act** Art. 9/12/14/15 & **ISO/IEC 42001**; `FEAT-007` / `FEAT-008`, `CR-033` / `CR-034`), and promotion of `logistics-ops` as the 5th product repository (`FEAT-013` / `CR-035`: 5-hop supervisor, `19` disjoint FastMCP tools, `30` adversarial cases, `UAT-1..UAT-6`).
  - `v1.1.0+` (`v1.X.X` Domain Extensions & AIoT Expansion): Post-`v1.0.0` configurable schemas, uniform product-level `trace_id` persistence, public 6th-product onboarding of `telemetry-ops` (`v0.1.0`, PUBLIC, `CR-042` / `FEAT-016`: AIoT Cold-Chain Sorter Cell with Protobuf Edition 2023, async gRPC + Mosquitto 2.0 MQTT, DuckDB bitemporal ledger, Z3 SMT `250 ms` invariants, Hypothesis chaos, and `4` disjoint `telemetry_*` FastMCP tools -> `23` cluster tools total; Hop-6 `sandbox-init` orchestration/SBOM onboarding tracked as follow-up sprint), and autonomous background agents inside domain apps.

---

## Non-Interactive CLI Execution (No Pagers in Automation)
- All automated shell loops, verification scripts, and `run_logged.sh` invocations **must** disable interactive terminal pagers (`less`/`more`) by setting `PAGER=cat`, `GIT_PAGER=cat`, and `GH_PAGER=cat` (`gh config set pager cat`) (or passing explicit `--no-pager` / `--json ... --jq ...` flags) so non-TTY and scripted runs never block or truncate stdout.

## Release Session Isolation & Bootstrap Handoff

- **One Release = One Dedicated Chat Session:** Every major/minor release cycle (`vX.Y.0`) MUST be executed in a fresh, dedicated assistant session to prevent context window drift and stale state leakage across releases.
- **Release Closure Prerequisite:** Before starting a new release session, the previous release MUST be closed with `docs/releases/vX.Y.Z-retrospective.md` and `docs/releases/vX.(Y+1).0-refine.md` committed and verified against offline documentation and release-hygiene gates (`pytest -m "not integration"`).
- **Mandatory Bootstrap Prompt in `vX.Y.Z-refine.md`:** Every `docs/releases/vX.Y.Z-refine.md` file MUST include a self-contained `## Next-Session Bootstrap Prompt` section containing exact repository state, verified baselines, architectural constraints, and first-step execution instructions so a fresh session can resume without guesswork.
- Keep Python string literals `<= 85` characters in patches (`ruff format` does not wrap long string literals, causing `E501 > 100`).

- **External NDA & Brand-Sanity Gate (Out-of-Repo Check):** Before publishing any repository or pushing a release to GitHub, run an out-of-repo brand/NDA sanity scanner (e.g., `python3 ~/projects/brand_sanity_check.py`) across all tracked and non-ignored untracked files (`git ls-files --cached --others --exclude-standard`) to confirm zero occurrences of real client, partner, or former-employer names in file paths or file contents. Keep all NDA/brand-sanity scripts, regex lists, and audit logs strictly outside Git repositories so the filter definitions themselves never leak into version control or trigger self-matches.

## HITL Review Gate & Anti-Cognitive-Debt Protocol

Prompt command: [`docs/prompts/explain-diff.md`](docs/prompts/explain-diff.md).

Human line-by-line review does not scale with agent output.
Verification is split into deterministic gates (linters, types, PyTest, Z3, SBOM/CBOM)
and a compact HITL gate before manual `git commit` sign-off.

### 1. `/explain-diff` (mandatory step in the `Implementer` role)

Executed immediately after generating `git diff` and **before** manual commit confirmation.
Line-by-line walkthroughs are prohibited; output strictly in 4 blocks:

1. **Invariants:** which business, Pydantic, or Z3 constraints are touched and how it is verified that they remain intact.
2. **Side Effects & Boundaries:** changes in I/O, DB/DuckDB schemas, API/MCP contracts, memory, and permissions (RBAC).
3. **Risk Focus (1–3 spots):** the most non-obvious places where a silent bug, race condition, or regression could hide.
4. **Scope Check (what did NOT change):** confirmation that no unsolicited refactoring or "AI slop" outside the task scope was introduced.

### 2. Concept Diagrams & Understanding Quiz

- **Diagrams (Mermaid / PlantUML in Git):** updated when module or actor boundaries change at PR/release boundaries. Cover the relevant layers:
  - `workflow` (states, transitions, HITL points)
  - `deployment` (nodes, containers, networks, volumes)
  - `layers` (domain boundaries: UI / API / core / storage)
  - `agents` (roles, isolation, supervision)
  - `communication` (gRPC/Protobuf, MQTT, HTTP/MCP, queues)
- **Short Quiz (2–3 questions):** focus on **edge cases and failure modes**, not syntax (e.g., *"What happens if actor X times out?"*, *"Why was this invariant chosen over the adjacent one?"*). If the author/reviewer cannot answer a question, the diff is considered under-understood and must be split or reviewed further.

### 3. UI HITL UAT (disposable interactive "microworlds")

Applies to all changes affecting UI templates, reports, aggregations, and dashboards (Starlette UI, rollup reports, telemetry panels).

- **Artifact:** disposable local HTML snapshot or read-only `localhost` server seeded with synthetic **edge-case data** (not happy-path fixtures):
  - empty dataset / `0` rows;
  - extreme values and long strings (layout and overflow check);
  - duplicate, missing, and out-of-order timestamps;
  - role / permission conflicts.
- **Protocol (60–90 sec):** short checklist of 3–5 manual checks (open → filter → trigger error → verify invariant visually) → manual sign-off.
- **Hygiene:** artifacts are written only to a gitignored directory inside the repo (e.g., `.artifacts/uat/`) and deleted after sign-off. `/tmp` is not used.

### 4. SDLC Metrics (flow and quality instead of PR volume)

Metrics are recorded at release boundaries (JSON log or DuckDB table) instead of counting opened PRs or lines of code:

- **Acceptance Rate (AR):** `merged_or_accepted / total_opened` (tracked alongside total PR volume). Industry reference (LinearB, 2026): ~32.7% for AI-PRs vs. ~84.5% for standard PRs.
- **First-Pass Acceptance:** share of tasks passing the HITL gate (`/explain-diff` + tests + UAT where relevant) on the first try, without rolling back to `SDET` or `Architect`.
- **Rework Cycles:** average number of bounces between hats per `CAPA` / `FEAT`.
- **Spec-to-Merge Lead Time:** time from spec freeze (`Architect`) to merge (split into review/UAT wait time and rework time).
- **PR Size Guardrail:** share of diffs exceeding ~300 lines; an upward trend signals the need to split tasks in the `Architect` role.

### Pre-HITL Gate (Hat 3 Exit)

Executed sequentially after lint, type, and `pytest` gates pass and before manual `git commit` / `git push`:

1. **Explain Diff:** Run `/explain-diff` (or summarize `git status -s` and `git diff` / new files by invariant and risk), then pause to ask if more details are needed.
2. **Repo UI UAT (conditional):** If the repo has an implemented local UI, launch it on `127.0.0.1`, print the URL, pause until confirmed done, then shut it down cleanly. Otherwise explicitly state that no repo-local UI exists and skip.
3. **Cluster HITL Sign-Off UI (`spanskikh`):** From `~/projects/spanskikh`, launch `python3 scripts/uat_dashboard.py --reports-dir ./reports --audit-log ./logs/uat_signoff.jsonl --port 8080`, print `http://127.0.0.1:8080/`, pause until all HITL records are complete, then shut it down cleanly.
   - **`Scope` field (prefilled, human-editable):** `agy` / `uat_dashboard.py` MUST prefill `Scope` with the concise **business goal of the technical scope** for the change, while keeping the field editable by the human reviewer before sign-off.
   - **`Commit SHA (optional)` field (pre-commit clarity):** Because Step 3 executes **before** the HITL `git commit`, no target commit SHA exists yet; leave the field blank or prefill it with the **pre-commit base `HEAD` SHA** explicitly labeled as pre-commit/optional rather than implying a final commit SHA already exists.
4. **HITL CLI Commands (copy-paste only; do NOT execute):** Print exact `cd <repo> && git diff && git add <allowlisted files> && git commit -m "<msg>" && git push` commands in commit order, noting any untracked files to exclude.
