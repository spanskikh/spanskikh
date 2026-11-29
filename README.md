# `spanskikh/spanskikh` — Neuro-Symbolic Verification Cluster (Governance & SSoT Hub)

[![Hub CI](https://github.com/spanskikh/spanskikh/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/spanskikh/actions/workflows/ci.yml)

## What This Repository Is & Who Uses It

**`spanskikh/spanskikh` (`v1.0.0`)** is the **documentation, architecture, regulatory compliance, and governance Single Source of Truth (SSoT) hub** for five standalone, local-first neuro-symbolic verification tools (`6` repositories total). This repository contains **no product `src/` source code**—it houses the frozen `v1.0.0` engineering standard (`DEVPROCESS.md`), architecture/product/compliance dossiers (`docs/ARCHITECTURE.md`, `docs/PRODUCT_GUIDE.md`, `docs/COMPLIANCE_PACK.md`), defect/CAPA/backlog registry, audit/logging shell tooling (`scripts/`), and hub verification tests (`tests/`).

The five product repositories indexed below solve a concrete operational problem for platform engineers, security/compliance teams, technical recruiters, hospitality/ledger operators, and supply-chain directors: **stopping LLM-generated JSON or text proposals from causing out-of-memory crashes, access-policy backdoors, fabricated resume/RFP claims, double-booked rooms/unbalanced ledgers, or unsafe warehouse slotting, non-compliant customs filings, and invalid multi-carrier routes.** Each tool treats the LLM strictly as an untrusted proposal generator and validates every proposal deterministically with `Pydantic v2`, the `Z3` SMT solver, and relational database constraints—running locally with zero paid cloud LLM API keys at runtime.

---

## Concrete `Input -> Action -> Output` Workflows

| Repository | Concrete Input | Action (CLI / MCP Tool) | Deterministic Output |
| :--- | :--- | :--- | :--- |
| **`spanskikh`** *(this hub)* | Markdown docs, `CHANGELOG.md`, `DEFECTS_AND_CAPA.md`, CI workflows, shell scripts | `.venv/bin/pytest -v` (pure validators + seeded mutation tests + script tests) | `0` violations (catches Cyrillic leaks, host paths, DSN secrets, duplicate IDs/headers, broken links/anchors, CI drift, script regressions) |
| **[`sandbox-init`](https://github.com/spanskikh/sandbox-init)** | Node RAM plan JSON: `{"hippo": {"llm_ram_gb": 12, "db_ram_gb": 4, "reserve_gb": 4}, "rhino": {"llm_ram_gb": 7, "db_ram_gb": 5, "reserve_gb": 3}}` | Single-repo `check_cluster_plan` (`FastMCP` `stdio` or `sandbox_init.verifier` / `.venv/bin/pytest -v -m "not integration"`); multi-repo 5-hop chain via `sandbox_init.orchestrator --scenario all` (requires all 5 sibling repos) | `UNSAT` (`rhino anti-affinity violation: r_llm > 6 requires r_db <= 4`) or `SAT` with verified slack GiB per node |
| **[`abstract-ops`](https://github.com/spanskikh/abstract-ops)** | Prioritized RBAC/underwriting ruleset JSON allowing `is_external=true, mfa_verified=false` or containing a shadowed rule | `audit_policy_ruleset` / `python -m abstract_ops.cegis --offline-demo` | `UNSAT` with `unsat_core` + exact counterexample vector, repaired via bounded CEGIS into `SAT` ruleset logged to `DuckDB` |
| **[`interview-ops`](https://github.com/spanskikh/interview-ops)** | Candidate SSOT experience JSON (`skills=["Python","Z3"]`, `2023..2024`) + tailored bullet claiming `"Kubernetes-based pipelines (2019-2024)"` | `audit_cv_proposal` / `python -m interview_ops.cegis --offline-demo` | `UNSAT` blocking unverified skill `"Kubernetes"` and forged year `2019`, or `SAT` with verified claims + honest `missing_required_skills` |
| **[`hostel-ops`](https://github.com/spanskikh/hostel-ops)** | Check-in JSON (`bed_id="BED-A1"`, days `[15, 18)`, split legs `+6000, +6000, -12000` cents) + authoritative DB `clean_state` | `audit_hostel_checkin` / `python -m hostel_ops.cegis --offline` | `SAT` (`sum == 0`, disjoint stay, `CLEAN` bed, `bed_id` bound) or `UNSAT` with iterative `Z3` `unsat_core` symbols (`23P01` backstop on live Postgres) |
| **[`logistics-ops`](https://github.com/spanskikh/logistics-ops)** | 3-node order payload: ASN/bin slotting, HS/TARIC customs textile fiber (`60% cotton, 20% wool`), and 320-PUDO COD route request | `verify_slotting` / `classify_customs` / `plan_delivery_route` / `python -m logistics_ops.mcp_server --offline-demo` | `SAT` optimal route (`LINEHAUL_IN_TRANSIT`, `PUDO-BER-001`) or fail-closed `UNSAT` (`HOLD_CUSTOMS`, `unsat_core: ["TEXTILE_COMPOSITION_NOT_100:CUS-BAD-01"]`) logged to `DuckDB` |

---

## Goal-Traceability Matrix

| Explicit Business & Technical Goals | Implicit Constraints & Non-Claims | Success Criteria (Exit Gates) | Risks & Mitigations | Tests & Metrics |
| :--- | :--- | :--- | :--- | :--- |
| **Eliminate silent AI operational failures** (OOM outages, RBAC/MFA backdoors, fabricated CV/RFP claims, double-booked rooms/unbalanced ledgers, unsafe warehouse slotting/customs/routing dispatches) for platform, security, recruiting, hospitality, and supply-chain teams via deterministic `Z3` SMT proofs, `Pydantic v2`, `PostgreSQL btree_gist`, and frozen SDLC governance. | **100% local-first runtime (zero paid cloud LLM APIs);** bounded `hippo` `24 GiB` / `rhino` `16 GiB` reference envelope; non-root `python:3.12-slim` containers. **Non-Claims:** offline `MockTransport` verifies solver/contract soundness (not live LLM accuracy); [`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md) delivers engineering readiness evidence (not legal certification) and separates SDLC `agy` usage from deploying-operator GDPR duties; no neural weight proofs (`ISO/IEC 24029`). | `0` false `SAT` escapes (`30/30` adversarial payloads, `180` policy specs, `0.0%` double-booking, `0.0%` logistics slotting/customs/routing false `SAT`); `Recall@3 >= 0.90`, `MRR >= 0.85`, `p95 < 150 ms`; `< 500 ms` p95 320-PUDO routing; `0` `ruff`/`mypy --strict`/release-audit violations across all 6 repos (`--check-sdlc --require-symlinks --check-compliance-doc --check-goals`); `42/42` hub seeded mutations; `0` SHA-256 bundle mismatches. | **OOM / policy bypass / hallucination / TOCTOU / logistics safety & customs breaches** -> Z3 `unsat_core()` + `btree_gist` (`23P01`) + 14-state DAG FSM; **Doc/registry/SBOM drift** -> pure-function validators + PEP 610 sanitizer + two-phase OS-isolated black-box audits (`sudo -u auditor -H`); **Evidence tampering** -> canonical SHA-256 Release Evidence Bundle. | `679` offline product tests (`102 + 54 + 51 + 47 + 425`) + `84` hub governance/script/mutation checks (`42` seeded mutations) = `763` total offline + `8/8` live `@pytest.mark.integration` tests (`v0.10.2`), `0` `ruff`/`mypy --strict` errors. |

## External Demo Scenarios

### Demo Track A: Business / Hiring Manager

**Goal (2–3 minutes, zero paid API keys or external cloud accounts):** Verify that this engineering portfolio stops expensive AI failure modes deterministically, proves compliance readiness honestly, and tests its own governance gates against seeded defects.

1. **What fails without deterministic verification:** Probabilistic LLM outputs can over-allocate server RAM, silently disable MFA in access policies, fabricate resume credentials, post double-booked rooms and unbalanced cash ledgers, or dispatch non-compliant customs filings and unsafe warehouse bin assignments—without raising syntax errors.
2. **Run one hub self-audit:** Clone this hub repository and run `.venv/bin/pytest -v` (`84` checks, `< 5` seconds) to confirm the governance suite catches `42` seeded defect counterexamples (broken links, count drift, legal overclaims, leaked secrets, and missing goal/demo coverage).
3. **Run any standalone product demo offline:** Execute `docker compose run --rm auditor` in `abstract-ops` (blocks an unsafe MFA bypass and repairs it into a proven safe policy in 2 iterations), `docker compose run --rm rag-qa` in `interview-ops` (blocks a hallucinated Kubernetes claim and reports an honest skill gap), `docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline` in `hostel-ops` (blocks dirty-room and unbalanced ledger check-ins), or `docker compose run --rm logistics python -m logistics_ops.mcp_server --offline-demo` in `logistics-ops` (routes a valid cross-border COD shipment while halting an incomplete 80% textile customs declaration)—demonstrating immediate, auditable risk reduction at zero runtime API cost.

### Demo Track B: Technical / Systems Architect

Reproduce the full cross-repository governance audit, 5-hop `FastMCP` `stdio` neuro-symbolic orchestration (`19` disjoint tools), 30-case adversarial regression gate, 6-scenario Business UAT suite, and SHA-256 Release Evidence Bundle verification locally:

```bash
# 1. Verify this governance hub (lint, strict typing, 42 seeded mutations, script tests)
.venv/bin/ruff check tests docs/dev-log
.venv/bin/mypy --strict tests docs/dev-log
.venv/bin/pytest -v

# 2. From sibling sandbox-init, run 5-hop FastMCP orchestration + adversarial + UAT gates
cd ../sandbox-init
PYTHONPATH=src .venv/bin/python -m sandbox_init.orchestrator --scenario all --strict-exit --format summary
./scripts/run_redteam_gate.sh --format summary
./scripts/run_business_uat.sh --scenario all --format summary

# 3. Enforce frozen SDLC, EU AI Act/ISO 42001 dossier, and 7-pillar goal traceability across all 6 repos
PYTHONPATH=src .venv/bin/python -m sandbox_init.release_audit \
  --all-repos --projects-root .. --target-version 1.0.0 \
  --check-sdlc --require-symlinks --check-compliance-doc --check-goals --format summary

# 4. Generate and verify canonical SHA-256 Release Evidence Bundle (5 product SBOMs + all gates)
PYTHONPATH=src .venv/bin/python -m sandbox_init.compliance_pack \
  --generate-bundle --projects-root .. --target-version 1.0.0 \
  --output logs/release-evidence-v1.0.0.json --format summary
PYTHONPATH=src .venv/bin/python -m sandbox_init.compliance_pack \
  --verify-bundle logs/release-evidence-v1.0.0.json --format summary
```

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

## Governance, Architecture & Product Navigation (`v1.0.0`)

- **Cluster Architecture & Verification Stack:** [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — Standalone offline vs. two-node cluster topology, 19-tool `FastMCP` `stdio` namespace contract across 5 product servers, `Z3` / `PostgreSQL` / `DuckDB` oracle stack, and active `v1.0.0` standards alignment.
- **Regulatory AI Compliance Pack (`CR-033` / `CR-034`):** [`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md) — EU AI Act (Art. 9, 12, 14, 15) & ISO/IEC 42001 control matrix, SDLC vs. runtime operator responsibility boundaries, explicit non-claims, and tamper-evident SHA-256 Release Evidence Bundle CLI (`python -m sandbox_init.compliance_pack`).
- **Business Product & Operator Guide:** [`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md) — Stakeholder workflows (`UAT-1..UAT-6`), prevented operational risks, prerequisite tables, and copy-pasteable offline + cluster quickstarts.
- **SDLC, Defect/CAPA & Release SSoT:** [`DEVPROCESS.md`](DEVPROCESS.md) · [`RELEASES.md`](RELEASES.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`docs/DEFECTS_AND_CAPA.md`](docs/DEFECTS_AND_CAPA.md) (`BUG-001..015`, `CAPA-001..018`, `FEAT-001..013`) · [`docs/releases/v0.10.2-retrospective.md`](docs/releases/v0.10.2-retrospective.md)

### Synthetic Multi-MCP Orchestration Showcase

The five products serve **separate operational domains** and run standalone. The diagram below illustrates the **synthetic 5-hop multi-MCP orchestration showcase** implemented in `sandbox-init` (`sandbox_init.orchestrator`) to exercise cross-repository `FastMCP` `stdio` composition, 19-tool namespace disjointness, fail-closed `UNSAT` short-circuiting, and W3C `trace_id` propagation across independent worker servers:

```mermaid
flowchart TB
    SI["A1: spanskikh/sandbox-init (v1.0.0) — Z3 Capacity, FastMCP Supervisor, Compliance Pack & SBOM"]
    AO["B1: spanskikh/abstract-ops (v1.0.0) — Z3 Priority Policy Auditor & CEGIS Repair Loop"]
    IO["C1: spanskikh/interview-ops (v1.0.0) — Hybrid RRF Retrieval & Z3 Anti-Hallucination Guard"]
    HO["D1: spanskikh/hostel-ops (v1.0.0) — PostgreSQL btree_gist (23P01), Clean-State & Z3 Ledger"]
    LO["E1: spanskikh/logistics-ops (v1.0.0) — Z3 Warehouse Slotting, Customs & 320-PUDO Routing"]
    SI -->|"Hop 1 -> Hop 2 (TRACEPARENT)"| AO
    AO -->|"Hop 2 -> Hop 3 (SAT Gate)"| IO
    IO -->|"Hop 3 -> Hop 4 (SAT Gate)"| HO
    HO -->|"Hop 4 -> Hop 5 (SAT Gate)"| LO
```

---

## 5-Repository Portfolio Matrix (`v1.0.0` Verified Release)

All five product repositories ship PEP 517 packaging (`pyproject.toml` `version = "1.0.0"`), active GitHub Actions CI, a standardized 5-section `docs/ENGINEERING_PROFILE.md`, `docs/ARCHITECTURE.md`, hardened non-root `python:3.12-slim` Docker setups, and standalone offline demos (`FEAT-006..008`, `FEAT-011..013`; `BUG-001..015` and `CAPA-014..018` are `RESOLVED / VERIFIED` in [`docs/DEFECTS_AND_CAPA.md`](docs/DEFECTS_AND_CAPA.md)):

| Repo & Live CI | Release Tag | System Architecture Pattern | Deterministic Verification Oracle | Verified Offline Suite & Standalone Demo (`FEAT-011`) |
| :--- | :--- | :--- | :--- | :--- |
| **A1: [`spanskikh/sandbox-init`](https://github.com/spanskikh/sandbox-init)**<br>[Architecture](https://github.com/spanskikh/sandbox-init/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/sandbox-init/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/sandbox-init/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/sandbox-init/actions/workflows/ci.yml) | `v1.0.0` | 5-hop `FastMCP` `stdio` Supervisor/Worker showcase (`19` tools), W3C `trace_id` Golden Replay (`6` scenarios, `CR-029`, `CR-035`), 30-case deterministic adversarial payload runner (`CR-030`, `CR-035`), frozen SDLC, compliance & goal-traceability auditor (`CR-028`, `CR-032`, `CR-033`, `CAPA-018`), SHA-256 Release Evidence Bundle CLI (`CR-034`), shared `CycloneDX` sanitizer (`CR-026`) | `Z3` multi-node RAM & anti-affinity SMT solver with `< 1` & overflow counterexamples (`BUG-014`), `200` `Hypothesis` topology & telemetry property cases, thread-safe `DuckDB` audit store (`BUG-009`), PEP 610 SBOM hygiene (`CAPA-007`), SHA-256 canonical bundle verification (`CR-034`) | `102` offline + `3/3` live integration tests (`0` `ruff`/`mypy --strict` errors), `30/30` adversarial blocks, `6/6` Golden Replays & UATs.<br>Single-repo: `.venv/bin/pytest -v -m "not integration"` or `docker compose run --rm verifier pytest -v -m "not integration"` (5-repo `orchestrator --scenario all` requires all 5 sibling repos) |
| **B1: [`spanskikh/abstract-ops`](https://github.com/spanskikh/abstract-ops)**<br>[Architecture](https://github.com/spanskikh/abstract-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/abstract-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/abstract-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/abstract-ops/actions/workflows/ci.yml) | `v1.0.0` | RBAC & financial underwriting policy verifier + bounded `CEGIS` self-correction loop (`1 <= max_iters <= 20`, async `DuckDB` offloading, `BUG-013`) exposed over `FastMCP` `stdio` | `Pydantic v2` unique `rule_id` validator (`BUG-013`), `Z3` priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`, `BUG-008`), real `unsat_core()`, MFA invariant proof, `Hypothesis` fuzzing, thread-safe `DuckDB` (`BUG-009`) | `54` offline + `1/1` live integration tests (`0` `ruff`/`mypy --strict` errors), `0` false `SAT` across `180` adversarial/fuzz specs.<br>`docker compose run --rm auditor` (or venv `python -m abstract_ops.cegis --offline-demo`) |
| **C1: [`spanskikh/interview-ops`](https://github.com/spanskikh/interview-ops)**<br>[Architecture](https://github.com/spanskikh/interview-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/interview-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/interview-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/interview-ops/actions/workflows/ci.yml) | `v1.0.0` | Grounded Hybrid RAG (`pgvector` + `tsvector` `RRF k=60` / `InMemoryHybridEngine`) + fail-closed `CEGIS` CV & technical-claim fact-checker (`proposal=None` when unconverged, `BUG-012`) over `FastMCP` `stdio` | `Pydantic v2` date-order validator (`start_year <= end_year`), hyphen-safe longest-match lexical guard (SSOT + `job_description` + canonical lexicon, `BUG-007`, `BUG-012`), indexed `Z3` `assert_and_track` + `unsat_core()`, `Hypothesis` property tests | `51` offline + `2/2` live integration tests (`0` `ruff`/`mypy --strict` errors); live `pgvector` RRF benchmark verified on `v0.10.2`: `Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 75.41 ms`.<br>`docker compose run --rm rag-qa` (or venv `python -m interview_ops.cegis --offline-demo`) |
| **D1: [`spanskikh/hostel-ops`](https://github.com/spanskikh/hostel-ops)**<br>[Architecture](https://github.com/spanskikh/hostel-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/hostel-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/hostel-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/hostel-ops/actions/workflows/ci.yml) | `v1.0.0` | Transactional OLTP hospitality check-in, housekeeping state machine, and triple-entry accounting verifier over `FastMCP` `stdio` with non-root Docker + Postgres healthcheck (`CAPA-015`) | `Z3` iterative `unsat_core()` (`BUG-011`), cross-bed `expected_bed_id` binding (`BUG-010`), zero-sum ledger conservation + authoritative DB `clean_state` gate (`BUG-006`), rejected check-in DuckDB audit trail, optimistic SQL `WHERE clean_state = 'CLEAN'`, `PostgreSQL btree_gist` (`23P01`, `BUG-001`) | `47` offline + `2/2` live integration tests (`0` `ruff`/`mypy --strict` errors); live `FOR UPDATE` + `btree_gist` `ExclusionViolation` verified on `rhino` (`v0.10.2`): `0.0%` double-booking escape.<br>`docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline` |
| **E1: [`spanskikh/logistics-ops`](https://github.com/spanskikh/logistics-ops)**<br>[Architecture](https://github.com/spanskikh/logistics-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/logistics-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/logistics-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/logistics-ops/actions/workflows/ci.yml) | `v1.0.0` | 3-node cross-border logistics verifier (warehouse inbound/slotting, HS/TARIC customs, 6-carrier 320-PUDO routing & returns) + 14-state DAG FSM + 7-tool `FastMCP` `stdio` server + Python-library `CEGIS` (`FEAT-013` / `CR-035`) | Exact `Decimal`/`z3.RealVal` + `label_vars` `unsat_core()` proofs (thermal/weight/volume/chemical-food/heavy-fragile slotting, 100% textile sums & lithium Wh caps, MTZ acyclic routing `< 500 ms` p95), idempotent webhook FSM, thread-locked `DuckDBAuditStore`, PEP 610 SBOM | `425` offline tests (`0` `ruff`/`mypy --strict` errors), `0.0%` false-`SAT` across warehouse, customs, and 320-PUDO routing `Hypothesis` suites.<br>`docker compose run --rm logistics python -m logistics_ops.mcp_server --offline-demo` |

---

## Core Engineering Pillars, Honest Scope & Standards Alignment

- **Zero-Trust LLM Boundaries:** Runtime product code treats LLMs strictly as untrusted proposal generators (`Pydantic v2` JSON Schema grammar decoding). Acceptance (`SAT`) or rejection (`UNSAT` + `unsat_core()` + counterexample) is decided exclusively by deterministic `Z3` SMT proofs, relational database constraints (`PostgreSQL btree_gist`), and `FastMCP` `stdio` contract tests.
- **Evaluating the Evaluator ("Who Tests the Tests?"):** In this hub repository, pure validator functions (`scan_hygiene`, `validate_changelog`, `validate_registry`, `validate_markdown_structure`, `validate_count_parity`, `validate_compliance_pack`, `validate_sdlc_freeze`, `validate_goal_traceability`) are verified against `42` parametrized seeded defect counterexamples alongside subprocess script tests (`tests/test_profile_quality.py`, `tests/test_run_logged.py`). Across the five product repositories, `Z3` verifiers, `Hypothesis` property suites, and `tests/test_docs_quality.py` mutation suites verify oracle soundness and optional live local `Ollama` doc rubrics (`CAPA-006`).
- **Two-Phase Black-Box Audit Governance (`CAPA-014`..`CAPA-018`):** Major and hardening releases undergo an isolated zero-context **Phase A Discovery Audit** (`scripts/create-audit-bundle.sh` + `scripts/run_isolated_audit.sh` under `sudo -u auditor -H`), followed by regression-tested remediation (`BUG-006..015`, `FEAT-011..013`) and a **Phase B Verification Re-Audit** + portfolio hub audit before tagging/pushing.
- **Active Deterministic Controls & `v1.0.0` Regulatory Compliance Pack (`CR-032..CR-035`):**
  - **Active in `v1.0.0`:** Deterministic symbolic-boundary verification (`Z3` SMT proofs + `Hypothesis` fuzzing + 30-case static adversarial payload suite inspired by `PyRIT` taxonomy across 6 families, no LLM in the loop), W3C `trace_id` / `DuckDB` audit trails, SDLC HITL Git gating (`CAPA-008`), sanitized `CycloneDX` SBOMs (`CAPA-007`, `5/5` product repos), formal regulatory compliance mapping dossier ([`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md) for **EU AI Act Art. 9, 12, 14, 15** & **ISO/IEC 42001**, `FEAT-007`), tamper-evident SHA-256 Release Evidence Bundle CLI (`python -m sandbox_init.compliance_pack`, `FEAT-008`), 7-pillar Goal-Traceability & Dual-Audience Readiness standard (`CAPA-018` / `FEAT-012`), 5th-product `logistics-ops` integration (`FEAT-013` / `CR-035`), and 100% local runtime inference (`Ollama`) / storage (`DuckDB`, `PostgreSQL`) with zero paid cloud API keys.
  - **Explicit Scope Disclosures:** Offline CI harnesses (`httpx.MockTransport` + real `Z3` + embedded `DuckDB`) are separated from live local `Ollama` + `PostgreSQL` `@pytest.mark.integration` benchmarks. Symbolic-boundary checks do not claim neural-network perturbation proofs (`ISO/IEC 24029`), and [`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md) provides engineering readiness evidence rather than legal certification. During SDLC authoring and `CAPA-014` black-box audits, the developer/auditor invokes the external cloud-backed Antigravity CLI (`agy`) over OAuth on repository source/bundles; full GDPR/BDSG operational workflows (DPIA, retention, erasure) remain deploying-operator responsibilities. See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) Section 5.

---

## Author & Portfolio Brief (For Hiring Managers & Principal Architects)

**Sergei Panskikh — Senior AI QA / SDET & Neuro-Symbolic Systems Architect**

This 6-repository portfolio (`v1.0.0` verified baseline: `679` offline product tests across `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, and `logistics-ops` + `84` hub governance/script/mutation checks in `spanskikh` = `763` total, plus `8/8` live `@pytest.mark.integration` tests verified on `v0.10.2`, `0` `ruff` / `mypy --strict` errors) demonstrates deterministic verification engineering for LLM-assisted systems: formal `Z3` SMT proofs (`unsat_core()`), `Pydantic v2` structural contracts, `PostgreSQL btree_gist` concurrency backstops, thread-safe `DuckDB` telemetry, bounded `CEGIS` repair, `Hypothesis` property fuzzing, sanitized `CycloneDX` SBOMs, tamper-evident SHA-256 compliance evidence bundles, 7-pillar goal-traceability verification (`CAPA-018`), and closed-loop two-phase black-box audit governance (`CAPA-014`..`CAPA-018`).
