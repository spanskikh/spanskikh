# Neuro-Symbolic Verification Cluster Architecture (`v1.0.0` + `telemetry-ops` `v0.1.0`)

System architecture specification for the **`spanskikh`** 7-repository neuro-symbolic AI & AIoT verification portfolio: one Single Source of Truth (SSoT) governance hub (`spanskikh/spanskikh`, `v1.0.0`) plus six interoperable `FastMCP` `stdio` verification products (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops` synchronized at `v1.0.0` with `BUG-001..015`, `CAPA-014..018`, and `FEAT-006..013` verified, plus 6th product `telemetry-ops` at `v0.1.0` PUBLIC under `CR-042` / `FEAT-016` / `CAPA-019` — `23` disjoint `FastMCP` `stdio` tools total = `19` `v1.0.0` baseline + `4` `telemetry_*` tools).

---

## 1. Architectural Thesis: Untrusted Neural Proposers & Edge Streams, Deterministic Symbolic Oracles

Probabilistic LLM agents and noisy AIoT edge streams cannot self-certify safety, security, accounting, logistics, cold-chain actuator, or data-integrity invariants. Across all six product repositories, this portfolio enforces a strict architectural separation:

1. **Untrusted Proposal & Edge Telemetry Synthesis Layer:** Local LLMs (`Ollama` running `qwen2.5-coder:7b` and `nomic-embed-text` with `Pydantic v2` JSON Schema grammar-constrained decoding, `temperature=0.0`)—deterministic `httpx.MockTransport` harnesses during offline CI—or binary AIoT edge frames (`Protobuf Edition 2023` over `Eclipse Mosquitto 2.0` MQTT and async bidirectional `gRPC` `StreamCellControl` in `telemetry-ops`) propose structured candidate artifacts or telemetry state transitions.
2. **Schema & Wire-Contract Boundary (`Pydantic v2` + `Protobuf Edition 2023`):** Rejects malformed payloads, type drift, `NaN`/`Inf` values, implicit zero-value defaults (`HasField` explicit presence), `*_UNSPECIFIED` enum codes, invalid ranges, and chronological inversions (`start_year > end_year`, `BUG-007`) before symbolic solving begins.
3. **Formal Symbolic & Storage Oracles (`Z3` SMT + Relational & Bitemporal Constraints):**
   - `Z3` theorem proving (`assert_and_track` + real `unsat_core()` extraction + counterexample models + lexicographic `z3.Optimize()` + bounded `250 ms` cyber-physical cell solving) mathematically decides acceptance (`SAT`) or fail-closed rejection (`UNSAT` / `EMERGENCY_HALT` / `QUARANTINE_DIVERT`).
   - Bounded **Counterexample-Guided Inductive Synthesis (`CEGIS`)** feeds minimal counterexamples back to the proposer until convergence or fail-closed termination.
   - Relational and bitemporal storage engines (`PostgreSQL` `btree_gist` range exclusion `23P01` + optimistic `WHERE clean_state = 'CLEAN'` SQL guards, `BUG-001` / `BUG-006`; thread-safe embedded `DuckDB` audit stores with per-path `threading.Lock` + retry backoff, `BUG-009`; and `DuckDB` half-open `[valid_from_ms, valid_to_ms)` bitemporal graph ledgers with `batch_id` idempotency in `telemetry-ops`) backstop concurrent and out-of-order execution.
4. **Protocol & Supply-Chain Perimeter (`FastMCP` `stdio` + `CycloneDX` SBOM):** Every domain verifier exposes typed JSON-RPC tools over `FastMCP` `stdio` with cluster-wide `23`-tool namespace disjointness across `6` product servers (`19` tools in the `v1.0.0` 5-hop showcase + `4` `telemetry_*` tools in `telemetry-ops` `v0.1.0`), W3C `trace_id` / `OpenInference` correlation (`CR-029`, `CR-035`), and PEP 610 sanitized `CycloneDX` SBOM provenance (`CAPA-007`, `5/5` `v1.0.0` product repos).

---

## 2. System Topology & `v1.0.0` 5-Hop `FastMCP` `stdio` Orchestration Showcase

> **Orchestration Scope Note:** The six products (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `telemetry-ops`) are **independent, standalone verification tools** serving separate operational domains. The 5-hop chain below is the **`v1.0.0` synthetic multi-MCP orchestration showcase** (`sandbox_init.orchestrator`, `19` disjoint tools) demonstrating cross-repository `FastMCP` `stdio` composition, fail-closed short-circuiting, and W3C `trace_id` propagation across independent worker servers. **F1: `spanskikh/telemetry-ops` (`v0.1.0`, PUBLIC)** extends the portfolio to `7` cluster repositories and `23` disjoint `FastMCP` tools (`+4` `telemetry_*` tools); Hop-6 onboarding into `sandbox-init` is tracked as the follow-up sprint.

```mermaid
flowchart TB
    HUB["spanskikh/spanskikh (v1.0.0)\nGovernance SSoT: DEVPROCESS, RELEASES, DEFECTS_AND_CAPA, COMPLIANCE_PACK, ARCHITECTURE"]

    subgraph CLUSTER["v1.0.0 5-Hop FastMCP stdio Showcase (19 Disjoint Tools, W3C trace_id)"]
        A1["A1: sandbox-init (v1.0.0)\nSupervisor Orchestrator, Z3 Capacity Solver,\nRelease Audit CLI, Compliance Pack, Adversarial Gate, SBOM Sanitizer"]
        B1["B1: abstract-ops (v1.0.0)\nZ3 Priority-Ordered Policy Auditor\n& Bounded CEGIS Repair"]
        C1["C1: interview-ops (v1.0.0)\nHybrid RRF Retrieval & Z3 Free-Text\nAnti-Hallucination Fact Guard"]
        D1["D1: hostel-ops (v1.0.0)\nZ3 Triple-Entry Ledger, Clean-State Gate\n& PostgreSQL btree_gist (23P01)"]
        E1["E1: logistics-ops (v1.0.0)\nZ3 Warehouse Slotting, HS/TARIC Customs,\n320-PUDO Routing & 14-State DAG FSM"]
        A1 -->|"Hop 1 -> Hop 2 (TRACEPARENT)"| B1
        B1 -->|"Hop 2 -> Hop 3 (SAT Gate)"| C1
        C1 -->|"Hop 3 -> Hop 4 (SAT Gate)"| D1
        D1 -->|"Hop 4 -> Hop 5 (SAT Gate)"| E1
    end

    F1["F1: telemetry-ops (v0.1.0, PUBLIC)\nProtobuf Ed.2023, gRPC + Mosquitto MQTT,\nDuckDB Bitemporal Ledger & Z3 Sorter Cell (4 telemetry_* Tools)"]

    HUB -.->|"Governs CAPA-001..019 & Release Gates"| A1
    HUB -.->|"Governs CAPA-001..019 & Release Gates"| B1
    HUB -.->|"Governs CAPA-001..019 & Release Gates"| C1
    HUB -.->|"Governs CAPA-001..019 & Release Gates"| D1
    HUB -.->|"Governs CAPA-001..019 & Release Gates"| E1
    HUB -.->|"Governs CAPA-019 & CR-042 (v0.1.0)"| F1
    E1 -.->|"Follow-up Sprint: Hop-6 Onboarding"| F1
```

### 2.1 FastMCP Tool Namespace Disjointness (`23` Tools Across `6` Product Servers: `19` `v1.0.0` + `4` `telemetry_*`)

| Repository | `FastMCP` Tools (`stdio`, JSON-RPC) | Formal Oracle & Persistence |
| :--- | :--- | :--- |
| **`sandbox-init`** (`v1.0.0`) | `check_cluster_allocation`, `check_cluster_plan`, `synthesize_valid_allocation`, `record_node_memory_telemetry` | `Z3` linear/implication RAM solver (`24 GiB` / `16 GiB`, anti-affinity, `< 1` & overflow diagnostics `BUG-014`), `/proc/meminfo`, thread-safe `DuckDB` (`BUG-009`), `.py` Cyrillic AST auditor (`BUG-014`), SHA-256 Compliance Pack CLI (`CR-034`) |
| **`abstract-ops`** (`v1.0.0`) | `audit_policy_ruleset`, `synthesize_verified_policy` | `Pydantic v2` unique `rule_id` guard (`BUG-013`), `Z3` priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`, `BUG-008`), real `unsat_core()`, bounded `CEGIS` (`1 <= max_iters <= 20`, async `DuckDB` `BUG-013`), thread-safe `DuckDB` (`BUG-009`) |
| **`interview-ops`** (`v1.0.0`) | `hybrid_search_ssot`, `generate_verified_cv_claims`, `audit_cv_proposal` | Hybrid `RRF` (`k=60`, `pgvector` + `tsvector` or `InMemoryHybridEngine`), `Z3` referential/date/hyphen-safe lexical skill guard (`BUG-007`, `BUG-012`), indexed `unsat_core()`, fail-closed MCP output (`BUG-012`), `DuckDB` IR telemetry |
| **`hostel-ops`** (`v1.0.0`) | `audit_hostel_checkin`, `ingest_operator_checkin_note`, `mark_bed_cleaned` | `Z3` zero-sum triple-entry conservation + authoritative DB `clean_state` gate (`BUG-006`) + cross-bed `expected_bed_id` binding (`BUG-010`) + iterative `unsat_core()` (`BUG-011`) + rejected check-in DuckDB audit trail, `PostgreSQL` `btree_gist` (`23P01`, `BUG-001`) |
| **`logistics-ops`** (`v1.0.0`) | `reconcile_inbound`, `verify_slotting`, `classify_customs`, `plan_delivery_route`, `apply_order_webhook`, `query_audit_trail`, `run_order_pipeline` | Exact `Decimal`/`z3.RealVal` + `label_vars` `unsat_core()` proofs across warehouse slotting, HS/TARIC customs compliance, and 6-carrier 320-PUDO MTZ routing (`< 500 ms` p95), 14-state DAG FSM with `event_id` deduplication, thread-locked `DuckDBAuditStore` (`rhino` `db_ram_gb=1, reserve_gb=3`) |
| **`telemetry-ops`** (`v0.1.0`, PUBLIC) | `telemetry_get_cell_topology`, `telemetry_verify_cell_state`, `telemetry_query_bitemporal_state`, `telemetry_run_chaos_simulation` | Explicit-presence `Protobuf Edition 2023`, async `gRPC` `StreamCellControl` + localhost `Mosquitto 2.0` MQTT (`127.0.0.1:18883`), `DuckDB` bitemporal `[valid_from_ms, valid_to_ms)` ledger with `batch_id` idempotency, `Z3` SMT safety proofs (`INV-01..04`, `250 ms` timeout, minimal `unsat_core`), `Hypothesis` seeded chaos (`CR-042` / `FEAT-016`) |

---

## 3. Dual Deployment Modes: Standalone Offline (`FEAT-011`) vs. Live Cluster / Edge Broker

Every product repository supports two clearly separated execution modes (`CAPA-014` / `FEAT-011`):

| Execution Mode | Runtime Footprint | Dependencies | What Is Verified |
| :--- | :--- | :--- | :--- |
| **Standalone Offline & CI Mode (`FEAT-011`)** | Single laptop or GitHub Actions runner (`python:3.12-slim` non-root `appuser` Docker image with named volumes & healthchecks, or local Python `>= 3.12` venv / `uv`) | **Zero paid API keys, zero `Ollama`, zero external DB/broker** (`httpx.MockTransport`, `InMemoryHybridEngine`, embedded `DuckDB`, isolated-PRNG chaos simulator) | Real `Z3` SMT proofs & iterative `unsat_core()`, `Hypothesis` property/chaos fuzzing, `FastMCP` `stdio` JSON-RPC contracts (`23` disjoint tools = `19` in `v1.0.0` 5-hop showcase + `4` `telemetry_*` standalone), `ThreadPoolExecutor` `DuckDB` concurrency (`BUG-009`) & bitemporal interval splits, `30/30` deterministic adversarial payload blocks (`CR-030`, `CR-035`), `6/6` Golden Trace replays (`CR-029`, `CR-035`), `6/6` Business UAT (`UAT-1..UAT-6`, `CR-031`, `CR-035`), SHA-256 Compliance Pack verification (`CR-034`), `CycloneDX` SBOM hygiene (`CAPA-007`, `5/5` `v1.0.0` product repos), and `*.md`/`*.py` quality gates (`714` offline product tests = `679` `v1.0.0` + `35` `telemetry-ops` `v0.1.0`, plus `84` hub governance/script/mutation checks = `798` total). |
| **Two-Node Local Cluster & Edge Broker Mode (`hippo` + `rhino` / `Mosquitto 2.0`)** | `hippo` (`24 GiB` RAM: `Ollama` `qwen2.5-coder:7b` + `nomic-embed-text` + agent host) <-> SSH tunnel (`127.0.0.1:15432`) <-> `rhino` (`16 GiB` RAM: `PostgreSQL` + `pgvector` + `btree_gist`), plus localhost `Eclipse Mosquitto 2.0` (`127.0.0.1:18883`) for `telemetry-ops` | Local `Ollama` daemon + live `PostgreSQL` (`sandbox_init.topology` auto-detects host vs. container endpoints), or local `eclipse-mosquitto:2.0` Docker service for `telemetry-ops` | Verified `8/8` live `@pytest.mark.integration` tests passed on `v0.10.2` (`EXIT_CODE: 0`: live `pgvector` + `tsvector` RRF benchmark `Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 75.41 ms`; live barrier-concurrency `FOR UPDATE` + `PostgreSQL btree_gist` `23P01` `ExclusionViolation`; live `/proc/meminfo` headroom telemetry; grammar-constrained live `Ollama` LLM-as-a-Judge doc rubrics `CAPA-006`) plus `1/1` live `Mosquitto 2.0` -> `gRPC` -> `Z3` -> `MQTT` integration test passed in `telemetry-ops` `v0.1.0` CI run `49130037953`. |

> **Honest Benchmarking Principle (`CAPA-014`):** Offline CI suites prove **verifier soundness, solver semantics, concurrency safety, protocol contracts, and loop plumbing** deterministically using real `Z3` and mocked LLM HTTP transports. They do not claim to benchmark stochastic live LLM reasoning accuracy; live inference requires the explicit `@pytest.mark.integration` / `--live` modes.

---

## 4. Verification & Governance Control Plane

### 4.1 Single Source of Truth (SSoT) & Anti-Duplication (`CAPA-004`, `CAPA-005`, `CAPA-008`)
- `spanskikh/spanskikh` is the canonical owner of [`DEVPROCESS.md`](../DEVPROCESS.md), [`RELEASES.md`](../RELEASES.md), [`docs/DEFECTS_AND_CAPA.md`](DEFECTS_AND_CAPA.md), [`docs/PRODUCT_GUIDE.md`](PRODUCT_GUIDE.md), [`GEMINI.md`](../GEMINI.md), and `docs/releases/*`.
- Product repositories are prevented by automated tests (`CLUSTER_DOC_DUPLICATE`) from keeping local copies of cluster governance files.
- Workspace instruction anchor `~/projects/GEMINI.md` (and `AGENTS.md` symlink) routes Antigravity CLI (`agy`) sessions to `spanskikh/DEVPROCESS.md`, enforcing the two-phase `--mode plan` -> `--mode accept-edits` gate (`CAPA-008`, `CAPA-009`) and strict Human-in-the-Loop (HITL) Git boundaries (`git commit`, `git tag`, `git push` are strictly human-executed).

### 4.2 Two-Phase Black-Box Audit Gate & OS-Isolated Runner (`CAPA-014`)
Before major or hardening releases (`v0.10.1`, `v0.10.2`, `v1.0.0`), the portfolio executes an adversarial two-phase zero-context audit cycle under OS-level isolation (`scripts/run_isolated_audit.sh` using `sudo -u auditor -H`, `stat`-verified `chmod 700` on both developer `$HOME` and `~auditor`, and a separate OAuth principal):
1. **Phase A — Discovery Audit:** Package each repository into an isolated bundle (`scripts/create-audit-bundle.sh`) and audit with zero author context from two lenses: *Prospective End-User (30-Second Value & Clean-Slate Reproducibility)* and *Senior Hiring Manager / Staff AI QA Architect (Marketing-to-Code Drift & Test Rigor)*. In `v0.10.1`, Phase A uncovered `BUG-006..009`, `*.py` docstring language drift, duplicate `CHANGELOG.md` headers, and container coupling.
2. **Phase B — Verification Re-Audit & Closure:** Patch all findings with regression/property tests, regenerate fresh repository bundles, and re-audit under `sudo -u auditor -H` (`~auditor/inbox/` read-only `0400` staging, `agy --mode plan`). In `v0.10.2`, Phase B remediation closed `BUG-010..014`, `CAPA-015`, and `CAPA-016` across all 5 repositories (`234` product + `68` hub = `302` offline checks, plus `8/8` live `@pytest.mark.integration` tests passed).

---

## 5. Active Engineering Controls & `v1.0.0` Regulatory Compliance Pack (`CR-032..CR-034`)

This section summarizes the **deterministic engineering controls** active across the cluster alongside the **active `v1.0.0` regulatory compliance dossier and tamper-evident SHA-256 Release Evidence Bundle (`FEAT-007`, `FEAT-008`)**.

### 5.1 Active Deterministic Engineering Controls (`v1.0.0`)

| Control Domain | Implemented Engineering Control (`v1.0.0`) | Explicit Scope Boundary | Verification Gate |
| :--- | :--- | :--- | :--- |
| **Symbolic-Boundary Formal Verification** | `Z3` SMT proofs with real `unsat_core()` extraction, `Pydantic v2` & `Protobuf Edition 2023` structural contracts, `PostgreSQL btree_gist` exclusion constraints (`23P01`), `Hypothesis` property/chaos fuzzing (`180+` policy specs, `200+` topologies, warehouse/customs/320-PUDO routing graphs, and seeded cold-chain sorter fault profiles in `telemetry-ops`), and a **30-case deterministic adversarial payload suite across 6 families inspired by `PyRIT` taxonomy (`CR-030`, `CR-035`)**. | Verifies deterministic symbolic/schema/SQL/edge-frame boundaries and static adversarial payload rejection (no LLM in the loop in `redteam.py`; simulated cell topology in `telemetry-ops` rather than physical PLC timing). Does **not** perform neural-network perturbation/weight robustness proofs (e.g., `ISO/IEC 24029` neural-network verification). | `tests/test_redteam_gate.py`, `tests/test_adversarial_cegis.py`, `tests/test_cluster_properties.py`, `tests/test_bug007_anti_hallucination.py`, `logistics-ops/tests/test_routing.py`, `telemetry-ops/tests/test_z3_invariants.py`, `telemetry-ops/tests/test_chaos_properties.py` |
| **SDLC Traceability, Risk/CAPA & Execution Logging** | Closed-loop defect/CAPA/feature register (`docs/DEFECTS_AND_CAPA.md`), W3C `trace_id` + `DuckDB` relational & bitemporal audit logs (`CR-029`, `CR-042`), PID-scoped `scripts/run_logged.sh` logs, frozen `v1.0.0` SDLC & 7-pillar goal-traceability conformance checks (`--check-sdlc --check-goals`, `CR-032`, `CAPA-018`), `Architect Clarify-Gate` & `ESC-01..ESC-05` escalation protocol (`CAPA-019`), and SDLC Human-in-the-Loop (HITL) Git gate (`CAPA-008`). | `CAPA-008` restricts developer coding agents from `git commit`/`tag`/`push` during software delivery; it is an SDLC governance boundary, **not** runtime operational human oversight over deployed AI decisions. | `tests/test_trace_and_replay.py`, `tests/test_run_logged.py`, `tests/test_profile_quality.py`, `sandbox_init.release_audit`, `telemetry-ops/tests/test_bitemporal_graph.py` |
| **Supply-Chain Provenance (`CycloneDX`)** | Deterministic two-run `CycloneDX` SBOM generation across all 5 `v1.0.0` product repos with shared PEP 610 `file://` URI scrubbing (`CR-026` / `CAPA-007` / `CR-035`); `telemetry-ops` (`v0.1.0`) onboarding into cluster SBOM & compliance bundle is tracked for the follow-up sprint. | Covers Python environment dependency provenance and host-path sanitization in CI artifacts. | `tests/test_sbom_and_contracts.py`, `.github/workflows/ci.yml` |
| **Local-First Runtime Execution & Cloud SDLC Disclosure** | All **runtime** product inference (`Ollama`), embeddings, edge brokering (`Mosquitto 2.0` on `127.0.0.1:18883`), `Z3` solving, and audit databases (`DuckDB` / `PostgreSQL`) execute 100% locally with zero paid cloud LLM API keys. | **Cloud SDLC/Audit Disclosure:** During software development and `CAPA-014` black-box audits, the developer/auditor invokes the external cloud-backed Antigravity CLI (`agy`) over OAuth on repository source/bundles. Full GDPR/BDSG operational controls (DPIA, retention schedules, erasure workflows, lawful-basis tracking) are outside the scope of these libraries. | `tests/test_release_hygiene.py`, `sandbox_init.release_audit` |

### 5.2 Active `v1.0.0` Regulatory Compliance Pack (`CR-033`, `CR-034`, `CR-035`) & Follow-Up Hop-6 Onboarding (`CR-042`)

- **`FEAT-007` (`CR-033`, Active `v1.0.0`):** [`docs/COMPLIANCE_PACK.md`](COMPLIANCE_PACK.md) formally maps implemented deterministic controls (while explicitly separating SDLC vs. runtime-operator responsibilities and non-certification boundaries) against **EU AI Act (Art. 9, 12, 14, 15)** and **ISO/IEC 42001 (Clauses 4–10 & Annex A)**, machine-verified by `validate_compliance_pack()` (`tests/test_profile_quality.py`) and `sandbox_init.release_audit --check-compliance-doc`.
- **`FEAT-008` (`CR-034` / `CR-035`, Active `v1.0.0`):** `python -m sandbox_init.compliance_pack` (`sandbox-init/scripts/run_compliance_pack.sh`) assembles sanitized `CycloneDX` SBOMs (`5/5` `v1.0.0` product repos), Golden Trace replays (`6/6`), 30-case deterministic adversarial reports, Business UAT reports (`UAT-1..UAT-6`), and release audit results (`6/6` `v1.0.0` repos) into a canonical tamper-evident SHA-256 Release Evidence Bundle verified via `--verify-bundle` and `--check-matrix`.
- **`FEAT-016` (`CR-042`, `telemetry-ops` `v0.1.0` PUBLIC):** Onboards `spanskikh/telemetry-ops` (`tag v0.1.0 @ ee89d9e`, `main e6f9a5c`, CI run `49130037953`) as the 6th product repository (`7` cluster repos total, `23` disjoint `FastMCP` `stdio` tools = `19` `v1.0.0` + `4` `telemetry_*`), passing standalone `release_audit --target-version 0.1.0 --check-sdlc --check-goals`; Hop-6 orchestration, 7th adversarial family, UAT, and compliance-bundle SBOM onboarding in `sandbox-init` are tracked as the follow-up sprint.
