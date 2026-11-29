# `spanskikh/spanskikh` — Neuro-Symbolic Verification Cluster (Governance & SSoT Hub)

[![Hub CI](https://github.com/spanskikh/spanskikh/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/spanskikh/actions/workflows/ci.yml)

## What This Repository Is & Who Uses It

**`spanskikh/spanskikh` (`v0.10.2`)** is the **documentation, architecture, and governance Single Source of Truth (SSoT) hub** for four standalone, local-first neuro-symbolic verification tools. This repository contains **no product `src/` source code**—it houses the cluster engineering standard, architecture/product guides, defect/CAPA/backlog registry, audit/logging shell tooling (`scripts/`), and hub verification tests (`tests/`).

The four product repositories indexed below solve a concrete operational problem for platform engineers, security/compliance teams, technical recruiters, and hospitality/ledger operators: **stopping LLM-generated JSON or text proposals from causing out-of-memory crashes, access-policy backdoors, fabricated resume/RFP claims, or double-booked rooms and unbalanced ledgers.** Each tool treats the LLM strictly as an untrusted proposal generator and validates every proposal deterministically with `Pydantic v2`, the `Z3` SMT solver, and relational database constraints—running locally with zero paid cloud LLM API keys at runtime.

---

## Concrete `Input -> Action -> Output` Workflows

| Repository | Concrete Input | Action (CLI / MCP Tool) | Deterministic Output |
| :--- | :--- | :--- | :--- |
| **`spanskikh`** *(this hub)* | Markdown docs, `CHANGELOG.md`, `DEFECTS_AND_CAPA.md`, CI workflows, shell scripts | `.venv/bin/pytest -v` (pure validators + seeded mutation tests + script tests) | `0` violations (catches Cyrillic leaks, host paths, DSN secrets, duplicate IDs/headers, broken links/anchors, CI drift, script regressions) |
| **[`sandbox-init`](https://github.com/spanskikh/sandbox-init)** | Node RAM plan JSON: `{"hippo": {"llm_ram_gb": 12, "db_ram_gb": 4, "reserve_gb": 4}, "rhino": {"llm_ram_gb": 7, "db_ram_gb": 5, "reserve_gb": 3}}` | Single-repo `check_cluster_plan` (`FastMCP` `stdio` or `sandbox_init.verifier` / `.venv/bin/pytest -v -m "not integration"`); multi-repo 4-hop chain via `sandbox_init.orchestrator --scenario all` (requires all 4 sibling repos) | `UNSAT` (`rhino anti-affinity violation: r_llm > 6 requires r_db <= 4`) or `SAT` with verified slack GiB per node |
| **[`abstract-ops`](https://github.com/spanskikh/abstract-ops)** | Prioritized RBAC/underwriting ruleset JSON allowing `is_external=true, mfa_verified=false` or containing a shadowed rule | `audit_policy_ruleset` / `python -m abstract_ops.cegis --offline-demo` | `UNSAT` with `unsat_core` + exact counterexample vector, repaired via bounded CEGIS into `SAT` ruleset logged to `DuckDB` |
| **[`interview-ops`](https://github.com/spanskikh/interview-ops)** | Candidate SSOT experience JSON (`skills=["Python","Z3"]`, `2023..2024`) + tailored bullet claiming `"Kubernetes-based pipelines (2019-2024)"` | `audit_cv_proposal` / `python -m interview_ops.cegis --offline-demo` | `UNSAT` blocking unverified skill `"Kubernetes"` and forged year `2019`, or `SAT` with verified claims + honest `missing_required_skills` |
| **[`hostel-ops`](https://github.com/spanskikh/hostel-ops)** | Check-in JSON (`bed_id="BED-A1"`, days `[15, 18)`, split legs `+6000, +6000, -12000` cents) + authoritative DB `clean_state` | `audit_hostel_checkin` / `python -m hostel_ops.cegis --offline` | `SAT` (`sum == 0`, disjoint stay, `CLEAN` bed, `bed_id` bound) or `UNSAT` with iterative `Z3` `unsat_core` symbols (`23P01` backstop on live Postgres) |

---

## Local Setup & Verification (This Repository — Clean Clone)

Prerequisites (GNU/Linux): **Python `>= 3.12`** (including `python3-venv` on Debian/Ubuntu), **`bash`**, **GNU `coreutils`** (`stat`, `id`, `date`, `install`, `mkfifo`, `tee`), and **glibc `getent`**.

```bash
git clone https://github.com/spanskikh/spanskikh.git
cd spanskikh
python3 -m venv .venv
.venv/bin/pip install ".[dev]"
.venv/bin/ruff check tests docs/dev-log
.venv/bin/mypy --strict tests docs/dev-log
.venv/bin/pytest -v
```

### Hub Operational Scripts (`scripts/`)

```bash
# 1. Logged execution with PID-scoped logs/ artifacts and 15-line stream cap (RUN_LOGGED_MAX_LINES)
./scripts/run_logged.sh hub_pytest -- .venv/bin/pytest -v

# 2. Standalone clean audit-bundle generator (uses git ls-files when inside a Git worktree; no sudo)
./scripts/create-audit-bundle.sh .

# 3. Side-effect-free dry-run of the OS-isolated zero-context audit runner (no files written)
./scripts/run_isolated_audit.sh spanskikh --dry-run --effort high
```

> **Maintainer-Only OS-Isolated Black-Box Audit Runner (`scripts/run_isolated_audit.sh`):** Supports `--dry-run` (100% side-effect-free), `--stage-only`, and `--execute` (`--effort low|medium|high|xhigh`), plus environment overrides `PROJECTS_ROOT` (default `<spanskikh>/..`), `BUNDLE_SCRIPT` (default `scripts/create-audit-bundle.sh`), and `AUDITOR_USER` (default `auditor`). Running `--stage-only` or `--execute` requires GNU/Linux (`bash`, `getent`, `stat`, `id`, `sudo`), sibling repository checkouts under `PROJECTS_ROOT/<repo>`, a dedicated OS user `auditor` with `chmod 700` and matching ownership verified on developer `$HOME`, `~auditor`, and `PROJECTS_ROOT` (when outside `$HOME`), a separate OAuth principal, and the external Antigravity CLI (`agy`) on `auditor`'s `PATH`.

### 60-Second Standalone Product Quickstarts (Offline, Zero API Keys)

Each product repository runs independently on Python `>= 3.12` (using `python3 -m venv .venv`; install `python3-venv` on Debian/Ubuntu if needed) or Docker Engine + Docker Compose v2 (see [`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md) Section 5 for all standalone quickstarts, the multi-repo orchestration demo, and live `Ollama` / `PostgreSQL` cluster prerequisites):

```bash
# Example: run abstract-ops standalone offline demo via Python venv (Python >= 3.12)
git clone https://github.com/spanskikh/abstract-ops.git
cd abstract-ops
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
PYTHONPATH=src .venv/bin/python -m abstract_ops.cegis --offline-demo

# Or via Docker Compose (non-root python:3.12-slim container)
docker compose run --rm auditor
```

---

## Governance, Architecture & Product Navigation (`v0.10.2`)

- **Cluster Architecture & Verification Stack:** [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — Standalone offline vs. two-node cluster topology, 12-tool `FastMCP` `stdio` namespace contract, `Z3` / `PostgreSQL` / `DuckDB` oracle stack, and active vs. planned standards scope.
- **Business Product & Operator Guide:** [`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md) — Stakeholder workflows (`UAT-1..UAT-5`), prevented operational risks, prerequisite tables, and copy-pasteable offline + cluster quickstarts.
- **SDLC, Defect/CAPA & Release SSoT:** [`DEVPROCESS.md`](DEVPROCESS.md) · [`RELEASES.md`](RELEASES.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`docs/DEFECTS_AND_CAPA.md`](docs/DEFECTS_AND_CAPA.md) (`BUG-001..014`, `CAPA-001..016`, `FEAT-001..011`) · [`docs/releases/v0.10.0-retrospective.md`](docs/releases/v0.10.0-retrospective.md)

### Synthetic Multi-MCP Orchestration Showcase

The four products serve **separate operational domains** and run standalone. The diagram below illustrates the **synthetic 4-hop multi-MCP orchestration showcase** implemented in `sandbox-init` (`sandbox_init.orchestrator`) to exercise cross-repository `FastMCP` `stdio` composition, 12-tool namespace disjointness, fail-closed `UNSAT` short-circuiting, and W3C `trace_id` propagation across independent worker servers:

```mermaid
flowchart TB
    SI["A1: spanskikh/sandbox-init (v0.10.2) — Z3 Capacity, FastMCP Supervisor, Adversarial Gate & SBOM"]
    AO["B1: spanskikh/abstract-ops (v0.10.2) — Z3 Priority Policy Auditor & CEGIS Repair Loop"]
    IO["C1: spanskikh/interview-ops (v0.10.2) — Hybrid RRF Retrieval & Z3 Anti-Hallucination Guard"]
    HO["D1: spanskikh/hostel-ops (v0.10.2) — PostgreSQL btree_gist (23P01), Clean-State & Z3 Ledger"]
    SI -->|"Hop 1 -> Hop 2 (TRACEPARENT)"| AO
    AO -->|"Hop 2 -> Hop 3 (SAT Gate)"| IO
    IO -->|"Hop 3 -> Hop 4 (SAT Gate)"| HO
```

---

## 4-Repository Portfolio Matrix (`v0.10.2` Verified Release)

All four product repositories ship PEP 517 packaging (`pyproject.toml`), active GitHub Actions CI, a standardized 5-section `docs/ENGINEERING_PROFILE.md`, `docs/ARCHITECTURE.md`, hardened non-root `python:3.12-slim` Docker setups, and standalone offline demos (`FEAT-011`; `BUG-001..014` and `CAPA-014..016` are `RESOLVED / VERIFIED (v0.10.2)` in [`docs/DEFECTS_AND_CAPA.md`](docs/DEFECTS_AND_CAPA.md)):

| Repo & Live CI | Release Tag | System Architecture Pattern | Deterministic Verification Oracle | Verified Offline Suite & Standalone Demo (`FEAT-011`) |
| :--- | :--- | :--- | :--- | :--- |
| **A1: [`spanskikh/sandbox-init`](https://github.com/spanskikh/sandbox-init)**<br>[Architecture](https://github.com/spanskikh/sandbox-init/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/sandbox-init/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/sandbox-init/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/sandbox-init/actions/workflows/ci.yml) | `v0.10.2`<br>(`2e01a30`) | 4-hop `FastMCP` `stdio` Supervisor/Worker showcase, W3C `trace_id` Golden Replay (`CR-029`), 25-case deterministic adversarial payload runner (`CR-030`), AST pre-release auditor with `.py` Cyrillic scan (`CR-028`, `BUG-014`), shared `CycloneDX` sanitizer (`CR-026`) | `Z3` multi-node RAM & anti-affinity SMT solver with `< 1` & overflow counterexamples (`BUG-014`), `200` `Hypothesis` topology & telemetry property cases, thread-safe `DuckDB` audit store (`BUG-009`), PEP 610 SBOM hygiene (`CAPA-007`) | `83` offline + `3/3` live integration tests (`0` `ruff`/`mypy --strict` errors), `25/25` adversarial blocks, `5/5` Golden Replays & UATs.<br>Single-repo: `.venv/bin/pytest -v -m "not integration"` or `docker compose run --rm verifier pytest -v -m "not integration"` (4-repo `orchestrator --scenario all` requires all 4 sibling repos) |
| **B1: [`spanskikh/abstract-ops`](https://github.com/spanskikh/abstract-ops)**<br>[Architecture](https://github.com/spanskikh/abstract-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/abstract-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/abstract-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/abstract-ops/actions/workflows/ci.yml) | `v0.10.2`<br>(`ef2f38f`) | RBAC & financial underwriting policy verifier + bounded `CEGIS` self-correction loop (`1 <= max_iters <= 20`, async `DuckDB` offloading, `BUG-013`) exposed over `FastMCP` `stdio` | `Pydantic v2` unique `rule_id` validator (`BUG-013`), `Z3` priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`, `BUG-008`), real `unsat_core()`, MFA invariant proof, `Hypothesis` fuzzing, thread-safe `DuckDB` (`BUG-009`) | `54` offline + `1/1` live integration tests (`0` `ruff`/`mypy --strict` errors), `0` false `SAT` across `180` adversarial/fuzz specs.<br>`docker compose run --rm auditor` (or venv `python -m abstract_ops.cegis --offline-demo`) |
| **C1: [`spanskikh/interview-ops`](https://github.com/spanskikh/interview-ops)**<br>[Architecture](https://github.com/spanskikh/interview-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/interview-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/interview-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/interview-ops/actions/workflows/ci.yml) | `v0.10.2`<br>(`8cf937c`) | Grounded Hybrid RAG (`pgvector` + `tsvector` `RRF k=60` / `InMemoryHybridEngine`) + fail-closed `CEGIS` CV & technical-claim fact-checker (`proposal=None` when unconverged, `BUG-012`) over `FastMCP` `stdio` | `Pydantic v2` date-order validator (`start_year <= end_year`), hyphen-safe longest-match lexical guard (SSOT + `job_description` + canonical lexicon, `BUG-007`, `BUG-012`), indexed `Z3` `assert_and_track` + `unsat_core()`, `Hypothesis` property tests | `51` offline + `2/2` live integration tests (`0` `ruff`/`mypy --strict` errors); live `pgvector` RRF benchmark verified on `v0.10.2`: `Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 75.41 ms`.<br>`docker compose run --rm rag-qa` (or venv `python -m interview_ops.cegis --offline-demo`) |
| **D1: [`spanskikh/hostel-ops`](https://github.com/spanskikh/hostel-ops)**<br>[Architecture](https://github.com/spanskikh/hostel-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/hostel-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/hostel-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/hostel-ops/actions/workflows/ci.yml) | `v0.10.2`<br>(`39c5170`) | Transactional OLTP hospitality check-in, housekeeping state machine, and triple-entry accounting verifier over `FastMCP` `stdio` with non-root Docker + Postgres healthcheck (`CAPA-015`) | `Z3` iterative `unsat_core()` (`BUG-011`), cross-bed `expected_bed_id` binding (`BUG-010`), zero-sum ledger conservation + authoritative DB `clean_state` gate (`BUG-006`), optimistic SQL `WHERE clean_state = 'CLEAN'`, `PostgreSQL btree_gist` (`23P01`, `BUG-001`) | `46` offline + `2/2` live integration tests (`0` `ruff`/`mypy --strict` errors); live `FOR UPDATE` + `btree_gist` `ExclusionViolation` verified on `rhino` (`v0.10.2`): `0.0%` double-booking escape.<br>`docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline` |

> **Horizontal Domain Scalability (Planned `v1.1.0` — `E1: logistics-ops`):** Because orchestration (`FastMCP` `stdio`), distributed observability (W3C `trace_id` + thread-safe `DuckDB` telemetry), supply-chain hygiene (`CycloneDX` SBOM sanitization), and release governance are decoupled from domain verifiers, future verticals such as **`E1: logistics-ops`** (no repository published yet) can onboard post-`v1.0.0` by registering a disjoint `FastMCP` worker + `Z3` oracle without changing platform internals.

---

## Core Engineering Pillars, Honest Scope & Standards Alignment

- **Zero-Trust LLM Boundaries:** Runtime product code treats LLMs strictly as untrusted proposal generators (`Pydantic v2` JSON Schema grammar decoding). Acceptance (`SAT`) or rejection (`UNSAT` + `unsat_core()` + counterexample) is decided exclusively by deterministic `Z3` SMT proofs, relational database constraints (`PostgreSQL btree_gist`), and `FastMCP` `stdio` contract tests.
- **Evaluating the Evaluator ("Who Tests the Tests?"):** In this hub repository, pure validator functions (`scan_hygiene`, `validate_changelog`, `validate_registry`, `validate_markdown_structure`, `validate_count_parity`) are verified against `30` parametrized seeded defect counterexamples alongside subprocess script tests (`tests/test_profile_quality.py`, `tests/test_run_logged.py`). Across the four product repositories, `Z3` verifiers, `Hypothesis` property suites, and `tests/test_docs_quality.py` mutation suites verify oracle soundness and optional live local `Ollama` doc rubrics (`CAPA-006`).
- **Two-Phase Black-Box Audit Governance (`CAPA-014`..`CAPA-016`):** Major and hardening releases undergo an isolated zero-context **Phase A Discovery Audit** (`scripts/create-audit-bundle.sh` + `scripts/run_isolated_audit.sh` under `sudo -u auditor -H`), followed by regression-tested remediation (`BUG-006..014`, `FEAT-011`) and a **Phase B Verification Re-Audit** + portfolio hub audit before tagging/pushing.
- **Active Deterministic Controls (`v0.10.2`) vs. Planned Regulatory Compliance Pack (`v1.0.0`):**
  - **Active today (`v0.10.2`):** Deterministic symbolic-boundary verification (`Z3` SMT proofs + `Hypothesis` fuzzing + 25-case static adversarial payload suite inspired by `PyRIT` taxonomy, no LLM in the loop), W3C `trace_id` / `DuckDB` audit trails, SDLC HITL Git gating (`CAPA-008`), sanitized `CycloneDX` SBOMs (`CAPA-007`), and 100% local runtime inference (`Ollama`) / storage (`DuckDB`, `PostgreSQL`) with zero paid cloud API keys.
  - **Explicit Scope Disclosures:** Offline CI harnesses (`httpx.MockTransport` + real `Z3` + embedded `DuckDB`) are separated from live local `Ollama` + `PostgreSQL` `@pytest.mark.integration` benchmarks. Symbolic-boundary checks do not claim neural-network perturbation proofs. During SDLC authoring and `CAPA-014` black-box audits, the developer/auditor invokes the external cloud-backed Antigravity CLI (`agy`) over OAuth on repository source/bundles; full GDPR/BDSG operational workflows (DPIA, retention, erasure) are outside library scope.
  - **Planned (`v1.0.0`, not yet implemented):** Formal compliance mapping dossier (`docs/COMPLIANCE_PACK.md`, `FEAT-007`) for **EU AI Act (Art. 9, 12, 14, 15)** and **ISO/IEC 42001**, plus the cryptographically hashed SHA-256 Release Evidence Bundle (`sandbox_init.compliance_pack`, `FEAT-008`). See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) Section 5.

---

## Author & Portfolio Brief (For Hiring Managers & Principal Architects)

**Sergei Panskikh — Senior AI QA / SDET & Neuro-Symbolic Systems Architect**

This 5-repository portfolio (`v0.10.2` verified baseline: `234` offline product tests across `sandbox-init`, `abstract-ops`, `interview-ops`, and `hostel-ops` + `68` hub governance/script/mutation checks in `spanskikh` = `302` total, plus `8/8` live `@pytest.mark.integration` tests passed, `0` `ruff` / `mypy --strict` errors) demonstrates deterministic verification engineering for LLM-assisted systems: formal `Z3` SMT proofs (`unsat_core()`), `Pydantic v2` structural contracts, `PostgreSQL btree_gist` concurrency backstops, thread-safe `DuckDB` telemetry, bounded `CEGIS` repair, `Hypothesis` property fuzzing, sanitized `CycloneDX` SBOMs, and closed-loop two-phase black-box audit governance (`CAPA-014`..`CAPA-016`).
