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
