# Portfolio-Wide Black-Box Audit Report: `spanskikh/spanskikh` (`v0.10.1`)

- **Audit Target:** `spanskikh/spanskikh` (`v0.10.1` SSoT Governance Hub & GitHub Profile Entrypoint)
- **Audit Scope:** Zero-context black-box review of bundled repository snapshot (`20261129-005924`)
- **Audit Lenses:** (1) LinkedIn Hiring Manager / Principal Systems & AI QA Architect; (2) Technical Governance & Cross-Document Due Diligence Auditor

---

## Executive LinkedIn & Governance Go / No-Go Verdict

| Gate / Decision Axis | Verdict | Critical | Major | Minor | Blocking Summary |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **LinkedIn Public Profile Promotion** | **CONDITIONAL GO** | 0 | 2 | 5 | `README.md` positioning, 4-repo matrix, and honest offline/live framing are strong, but `.github/workflows/ci.yml` is absent from the bundle, `CAPA-013`/`FEAT-009..010` are missing from `DEFECTS_AND_CAPA.md`, and `PRODUCT_GUIDE.md` retains pre-`BUG-008`/`CAPA-014` wording. |
| **Opening `v1.0.0` Release Freeze** | **NO-GO** | 0 | 4 | 5 | `docs/releases/v1.0.0-refine.md` and `GEMINI.md` are stale at `v0.10.0` / `CAPA-001..012` (`166` vs `197` tests), omitting `CAPA-014` and `FEAT-011`; `v0.8.0-refine.md` and `v0.9.0-refine.md` have unclosed Markdown code fences missed by `test_profile_quality.py`. |
| **Security, PII & Language Hygiene** | **PASS** | 0 | 0 | 1 | `0` Cyrillic characters, `0` real `/home/<user>/` or `/Users/<user>/` leaks, `0` secrets/tokens, `0` `TODO`/`TBD`/`FIXME` placeholders, and `0` duplicate `CHANGELOG.md` headers across all bundled files. |

---

## Top-3 Blockers Before LinkedIn Promotion & `v1.0.0` Freeze

1. **[Major] Missing `.github/workflows/ci.yml` in Repository Tree:** Only `docs/ci/ci.yml` is present and tested by `tests/test_profile_quality.py`; active GitHub Actions gating on the root profile hub is unverified/inactive.
2. **[Major] Stale `v1.0.0` Refinement & Workspace Anchor (`docs/releases/v1.0.0-refine.md`, `GEMINI.md`):** Both files still cite the `v0.10.0` baseline (`166` product tests, `CAPA-001..012`), omitting `v0.10.1` (`197` product tests, `BUG-006..009`, `FEAT-011`) and the mandatory `CAPA-014` Two-Phase Black-Box Audit Gate.
3. **[Major] Registry Numbering Gaps (`CAPA-013`, `FEAT-009`, `FEAT-010`) & Pre-`BUG-008` Wording in `docs/PRODUCT_GUIDE.md`:** `README.md` advertises `CAPA-001..014` and `FEAT-001..011`, but three IDs do not exist in `docs/DEFECTS_AND_CAPA.md`; meanwhile `docs/PRODUCT_GUIDE.md` Section 3.2 still describes the pre-`BUG-008` equal-priority verifier and unqualified `<= 2` iteration CEGIS convergence.

---

## Perspective 1: LinkedIn Hiring Manager / Principal Systems & AI QA Architect

### Evaluation Summary
- **30-Second Positioning & Narrative Coherence:** Strong. The lead headline and opening paragraph in `README.md` establish concrete, non-buzzwordy differentiation (`Z3` `unsat_core()`, `Pydantic v2`, `PostgreSQL btree_gist`, `DuckDB`, `CEGIS`, `Hypothesis`, `CycloneDX SBOM`) cleanly mapped to all four product repositories.
- **Portfolio Scannability & Time-to-Proof:** High. The 4-repository matrix exposes version (`v0.10.1`), commit SHA, live CI badge, architecture pattern, deterministic oracle, offline test count, and standalone CLI/Docker quickstarts in one view. Minor friction remains from internal governance jargon, asymmetric `hostel-ops` Docker quickstart coverage, and mixing a planned `v1.1.0` row into a "4-Repository" matrix.
- **Credibility & Honest Verification Boundaries:** Mostly rigorous in `README.md` and `docs/ARCHITECTURE.md` (explicitly separating `MockTransport`/`InMemoryHybridEngine` offline CI from live `Ollama`/`PostgreSQL` integration runs), but undermined by stale unqualified claims in `docs/PRODUCT_GUIDE.md` (detailed below).

### Findings

- **[Severity: Major]**
- **Location:** `docs/PRODUCT_GUIDE.md`, Section 3.2 (`abstract-ops`, bullets 2) & Section 4.3 (`UAT-2` and `UAT-3` rows)
- **Finding:** Section 3.2 still describes pre-`BUG-008` Z3 semantics (`"Proves no input vector simultaneously satisfies an ALLOW and a DENY rule at the same priority level"` and `"UNSAT(e2 and not e1)"`) and makes an unqualified live-sounding claim (`"feeds it back to the local LLM (CEGIS), converging on a mathematically verified policy in <= 2 iterations"`), contradicting both Section 2 of the same file (`priority-ordered effective activation` and `mock-transport CI repair converges in 2 iterations`) and `CAPA-014`'s honest-benchmarking rule. Similarly, Section 4.3 (`UAT-3`) lists live `pgvector` benchmark figures (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.22 ms`) inside an offline UAT table without clarifying whether `UAT-3` validates an offline fixture or live retrieval. Sections 3.3 and 3.4 also omit `BUG-007` (`job_description` lexical guard / `start_year <= end_year`) and `BUG-006` (authoritative DB `clean_state` + optimistic SQL `WHERE clean_state = 'CLEAN'`).
- **Minimal Fix:** Update `docs/PRODUCT_GUIDE.md` Section 3.2 to reflect `BUG-008` priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`) and explicitly qualify `<= 2 iterations` as the offline `httpx.MockTransport` CI harness; add `BUG-007` and `BUG-006` controls to Sections 3.3 and 3.4; clarify in Section 4.3 (`UAT-2`/`UAT-3`) which assertions run offline vs. reference live `pgvector` benchmarks.

- **[Severity: Minor]**
- **Location:** `README.md`, 4-Repository Portfolio Matrix (`hostel-ops` and `E1: logistics-ops` rows)
- **Finding:** Three scannability/time-to-proof inconsistencies appear in the portfolio matrix: (1) `D1: hostel-ops` omits a `docker compose` standalone quickstart command (`abstract-ops`, `interview-ops`, and `sandbox-init` all include one), and CLI invocation style varies (`abstract-ops` omits `PYTHONPATH=src` while the other three include it; `hostel-ops` uses `--offline` vs `--offline-demo`); (2) `E1: logistics-ops (Planned — v1.1.0)` is placed inside a table titled `4-Repository Portfolio Matrix`, mixing an unbuilt roadmap item with four CI-verified repositories; (3) the hub repository `spanskikh/spanskikh` itself has no CI status badge in `README.md`.
- **Minimal Fix:** Add the standalone `docker compose` command to the `hostel-ops` row (and standardize `PYTHONPATH=src` usage), move `logistics-ops` out of the 4-repository table into the `Horizontal Domain Scalability` callout below it, and add a CI badge for `spanskikh/spanskikh` once `.github/workflows/ci.yml` is active.

- **[Severity: Minor]**
- **Location:** `README.md`, opening paragraph & 30-Second Portfolio Brief (lines 3–5)
- **Finding:** External hiring managers clicking from LinkedIn immediately encounter undefined internal tracking IDs (`CAPA-014`, `FEAT-011`) and an unbenchmarked timing claim (`"runs an offline end-to-end verification demo in under 60 seconds"`—no wall-clock demo duration is recorded in `CHANGELOG.md` or `RELEASES.md`).
- **Minimal Fix:** Lead with plain-English capability descriptions (`two-phase black-box audit governance`, `standalone offline demo`) while keeping `(CAPA-014)` / `(FEAT-011)` secondary, and either log measured offline demo runtimes in `CHANGELOG.md` or replace `"in under 60 seconds"` with `"with a single offline CLI or Docker command"`.

---

## Perspective 2: Technical Governance & Cross-Document Due Diligence Auditor

### Cross-Document Alignment Verification Matrix

| Check Dimension | Verified State Across `README.md`, `ARCHITECTURE.md`, `RELEASES.md`, `CHANGELOG.md`, `DEFECTS_AND_CAPA.md`, `pyproject.toml` | Contradictions / Drift Detected |
| :--- | :--- | :--- |
| **Release Version** | `v0.10.1` / `0.10.1` aligned across `README.md`, `ARCHITECTURE.md`, `RELEASES.md`, `CHANGELOG.md`, `DEFECTS_AND_CAPA.md`, `pyproject.toml` | `docs/releases/v1.0.0-refine.md` stale at `v0.10.0`; `docs/PRODUCT_GUIDE.md` Sec. 4 says `"In v0.10.0"` |
| **Commit SHAs & Tags** | `sandbox-init` (`aa2bf73`), `abstract-ops` (`311594e`), `interview-ops` (`7a7868b`), `hostel-ops` (`dc4e07f`), all `tag: v0.10.1` — **100% consistent** | None |
| **Test Counts** | `75 + 47 + 44 + 31 = 197` offline product tests (`+31` over `166` in `v0.10.0`) + `3` hub tests (`200` total) — **100% consistent** in `v0.10.1` docs | `docs/releases/v1.0.0-refine.md` still cites `v0.10.0` counts (`69+36+31+30 = 166` + `3` = `169`) |
| **ID Ranges & Statuses** | `BUG-001..009` all present and `RESOLVED / VERIFIED`; `CR-000..034` accounted for (`CR-000..031` closed, `CR-032..034` refined for `v1.0.0`) | `CAPA-013`, `FEAT-009`, and `FEAT-010` are **missing** from `docs/DEFECTS_AND_CAPA.md` despite `CAPA-001..014` / `FEAT-001..011` claims |
| **Relative Links & URLs** | All relative Markdown links in `README.md`, `ARCHITECTURE.md`, `PRODUCT_GUIDE.md`, `RELEASES.md`, `docs/releases/*` resolve to existing bundled files; all GitHub URLs and CI badges are well-formed | `tests/test_profile_quality.py` only validates links in 4 of 23 Markdown files |
| **Mermaid & Fences** | All 3 Mermaid diagrams (`README.md`, `ARCHITECTURE.md`, `PRODUCT_GUIDE.md`) use valid syntax | `docs/releases/v0.8.0-refine.md` and `v0.9.0-refine.md` have **unclosed** ```` ```text ```` fences; `README.md` Mermaid topology (star) diverges from `ARCHITECTURE.md` (4-hop chain) |
| **Hygiene & Security** | `0` Cyrillic chars, `0` hardcoded `/home/<user>/` or `/Users/<user>/` paths, `0` secrets, `0` `TODO`/`TBD`/`FIXME`, `0` duplicate `CHANGELOG.md` headers | `.github/workflows/ci.yml` missing from bundle; `scripts/run_logged.sh` omits `PAGER=cat` exports mandated by `DEVPROCESS.md` |

### Findings

- **[Severity: Major]**
- **Location:** Repository root (`.github/workflows/ci.yml` absent; only `docs/ci/ci.yml` present) and `tests/test_profile_quality.py` (line 53)
- **Finding:** The bundled Directory Tree includes dot-directories (`.mypy_cache`, `.pytest_cache`, `.ruff_cache`), but `.github/workflows/ci.yml` is absent; only the staged template `docs/ci/ci.yml` exists. Furthermore, `tests/test_profile_quality.py` asserts `ROOT / "docs/ci/ci.yml"` rather than `.github/workflows/ci.yml`, while `docs/ARCHITECTURE.md` (Section 5) cites `.github/workflows/ci.yml` as an active verification gate. If `.github/workflows/ci.yml` is not tracked in `spanskikh/spanskikh`, GitHub Actions CI is not executing on pushes or PRs to the hub repository.
- **Minimal Fix:** Copy/promote `docs/ci/ci.yml` to `.github/workflows/ci.yml` (or confirm it is committed and included in audit bundles), assert `.github/workflows/ci.yml` exists and stays in sync with `docs/ci/ci.yml` inside `tests/test_profile_quality.py`, and verify a green workflow run on `main`.

- **[Severity: Major]**
- **Location:** `docs/releases/v1.0.0-refine.md` (lines 3, 9, 25, 45–68) and `GEMINI.md` (lines 9, 21, 52)
- **Finding:** `RELEASES.md` (`v0.10.1` section) links directly to `docs/releases/v1.0.0-refine.md` as the next major refinement, yet `v1.0.0-refine.md` was never updated after `v0.10.1`: its baseline, `CR-032` scope, and `Next-Session Bootstrap Prompt` still specify `v0.10.0`, `166` offline product tests (`69/36/31/30`), `CAPA-001..012`, and `FEAT-001..008`, completely omitting `v0.10.1` (`197` tests, `BUG-006..009`, `FEAT-011`) and the mandatory `CAPA-014` Two-Phase Black-Box Audit Gate. Similarly, `GEMINI.md` (the active workspace anchor loaded by `agy`) still references `CAPA-001..012` and omits `CAPA-014`. Starting `v1.0.0` from these files violates `DEVPROCESS.md`'s bootstrap handoff rule and risks skipping `CAPA-014` before `v1.0.0` tagging.
- **Minimal Fix:** Update `docs/releases/v1.0.0-refine.md` (baseline, `CR-032` scope, and `Next-Session Bootstrap Prompt`) to reflect the verified `v0.10.1` baseline (`197` offline product tests + `3` hub = `200`, tags `v0.10.1`, `CAPA-001..014`, `FEAT-001..011`) and update `GEMINI.md` to reference `CAPA-001..014` and the `CAPA-014` Two-Phase Black-Box Audit & full-tree `*.py` hygiene gates.

- **[Severity: Major]**
- **Location:** `docs/DEFECTS_AND_CAPA.md` (`Detailed Records` and `Feature Backlog (FEAT-XXX)`), cross-referenced by `README.md` (line 15) and `docs/ARCHITECTURE.md` (Mermaid diagram)
- **Finding:** `README.md` and `docs/ARCHITECTURE.md` cite contiguous ranges `CAPA-001..014` and `FEAT-001..011`, and `docs/DEFECTS_AND_CAPA.md` (`FEAT-006`) cites `CAPA-001..014`. However, **`CAPA-013`**, **`FEAT-009`**, and **`FEAT-010`** do not exist anywhere in `docs/DEFECTS_AND_CAPA.md` (an orphaned anchor reference to `### CAPA-013: Sequential Three-Hats Role Pipeline for agy (v1.0.0 Target)` remains visible in `docs/dev-log/20261128-224000_v0.10.1_register-blackbox-capa014.py`). `tests/test_profile_quality.py` missed these gaps because it checks a non-contiguous hardcoded list of IDs.
- **Minimal Fix:** Either register `CAPA-013`, `FEAT-009`, and `FEAT-010` explicitly as `Superseded / Deferred` / `Reserved` entries in `docs/DEFECTS_AND_CAPA.md` (preserving audit-trail numbering integrity), or renumber/document the skipped IDs explicitly; then add a sequential ID-completeness check in `tests/test_profile_quality.py`.

- **[Severity: Minor]**
- **Location:** `docs/releases/v0.8.0-refine.md` (line 14 to EOF), `docs/releases/v0.9.0-refine.md` (line 25 to EOF), and `tests/test_profile_quality.py` (lines 116–142)
- **Finding:** Both `docs/releases/v0.8.0-refine.md` and `docs/releases/v0.9.0-refine.md` open a ```` ```text ```` fenced block for `## Next-Session Bootstrap Prompt` and never close it with ```` ``` ````. `tests/test_profile_quality.py` failed to catch this because `count("\`\`\`") % 2 == 0` is asserted only on `README.md`, and local link validation is restricted to 4 files (`README.md`, `RELEASES.md`, `docs/ARCHITECTURE.md`, `docs/PRODUCT_GUIDE.md`) rather than all tracked `*.md` files.
- **Minimal Fix:** Append closing ```` ``` ```` fences to `docs/releases/v0.8.0-refine.md` and `docs/releases/v0.9.0-refine.md`, and extend `tests/test_profile_quality.py` to enforce balanced code fences and valid relative links across all tracked `*.md` files.

- **[Severity: Minor]**
- **Location:** `scripts/run_logged.sh`, `DEVPROCESS.md` (`Non-Interactive CLI Execution` & Section 3/5), and `docs/PRODUCT_GUIDE.md` (Section 5)
- **Finding:** Three operational process-vs-implementation drifts exist: (1) `DEVPROCESS.md` mandates that `run_logged.sh` invocations disable pagers via `PAGER=cat`, `GIT_PAGER=cat`, and `GH_PAGER=cat`, and cap stdout summaries to `<= 15` lines, but `scripts/run_logged.sh` does not export those variables and streams unbounded output via `tee` (and has no unit test in `tests/test_profile_quality.py`); (2) `DEVPROCESS.md` Section 5 omits `v0.10.1` (`CAPA-014`/`FEAT-011`) and `v1.1.0` (`logistics-ops`) from the roadmap; (3) `docs/PRODUCT_GUIDE.md` Section 5 only lists `~/projects/sandbox-init` local multi-repo commands, omitting standalone `FEAT-011` Docker/CLI commands despite the intro promising them.
- **Minimal Fix:** Export `PAGER=cat GIT_PAGER=cat GH_PAGER=cat` at the top of `scripts/run_logged.sh` (and align `DEVPROCESS.md` wording on `run_logged.sh` streaming vs. chat paste summary caps), add a smoke test for `scripts/run_logged.sh`, add `v0.10.1` to `DEVPROCESS.md` Section 5, and add a compact standalone `FEAT-011` Docker/CLI subsection to `docs/PRODUCT_GUIDE.md` Section 5.

- **[Severity: Minor]**
- **Location:** `README.md` (Mermaid diagram, lines 17–25) vs. `docs/ARCHITECTURE.md` (Section 2 Mermaid diagram) and `docs/PRODUCT_GUIDE.md` (Section 2 Mermaid diagram)
- **Finding:** `README.md` renders a star/fan-out topology (`SI --> AO`, `SI --> IO`, `SI --> HO`), whereas `docs/ARCHITECTURE.md` and `docs/PRODUCT_GUIDE.md` render a sequential 4-hop pipeline (`A1 -> B1 -> C1 -> D1`). Additionally, `docs/DEFECTS_AND_CAPA.md` mixes `##` and `###` heading levels across `CAPA-001..014` under `## Detailed Records` (missing a blank line between `CAPA-002` and `CAPA-003`).
- **Minimal Fix:** Align the `README.md` Mermaid diagram with the 4-hop sequential Supervisor/Worker flow (or label the edges to clarify control-plane dispatch vs. sequential `SAT`-gated pipeline), and normalize all `CAPA-XXX` entries in `docs/DEFECTS_AND_CAPA.md` under `## Detailed Records` to `###`.

- **[Severity: Minor]**
- **Location:** `docs/dev-log/20261128-224000_v0.10.1_register-blackbox-capa014.py` and `docs/ci/ci.yml` (lines 20–23)
- **Finding:** `docs/ci/ci.yml` runs `ruff check tests` and `mypy --strict tests`, excluding `docs/dev-log/*.py`. The bundled dev-log script `20261128-224000_v0.10.1_register-blackbox-capa014.py` contains lines exceeding 100 characters (and a 94-character single-line string literal `matrix_anchor`), and the bundle directory tree includes local cache artifacts (`.mypy_cache/`, `.pytest_cache/`, `.ruff_cache/`, `tests/__pycache__/`).
- **Minimal Fix:** Document `docs/dev-log/` as frozen historical scripts excluded from `ruff` line-length gates (or wrap lines in future dev-log scripts), and exclude `.mypy_cache`, `.pytest_cache`, `.ruff_cache`, and `__pycache__` in `create-audit-bundle.sh` so future audit bundles contain only Git-tracked sources.