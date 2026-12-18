# Business Product & Practical Use-Case Guide (`v1.5.0` Hub + `sandbox-init` `v1.6.0` + `abstract-ops` `v2.2.0` + `logistics-ops` `v2.2.0` + `interview-ops` & `hostel-ops` `v1.2.0` + `telemetry-ops` `v0.3.0` + `fin-ops` `v0.1.0`)

Practical executive and operator guide explaining what business problems the seven products in the `spanskikh` neuro-symbolic cluster (anchored by machine-readable [`cluster_manifest.json`](../cluster_manifest.json), `CR-046` / `CR-049` / `CR-050` / `CR-051` / `CR-052` / `CR-053` / `CR-054` / `FEAT-020` / `FEAT-032..041` / `CAPA-020` / `CAPA-024` / `CAPA-025` / `CAPA-026`: `sandbox-init` at `v1.6.0`, `interview-ops` & `hostel-ops` synchronized at `v1.2.0`, `abstract-ops` at `v2.2.0`, `logistics-ops` at `v2.2.0`, 6th public product `telemetry-ops` at `v0.3.0`, plus 7th product `fin-ops` at `v0.1.0`) and the 7-hop `FastMCP` `stdio` Supervisor/Worker showcase (`32` disjoint product + `3` governance cluster tools = `4 + 3 + 3 + 3 + 10 + 5 + 4`) solve today, the operational risks they prevent, how stakeholder workflows are verified by the automated **End-to-End Business UAT Suite (`UAT-1..UAT-8`, `CR-031`, `CR-035`, `CR-042..CR-046`, `CR-054`)**, and how engineering managers and operators run them standalone offline (`FEAT-011`) or against a local cluster / edge broker.

---

## 1. Executive Summary: Why Neuro-Symbolic Verification Matters for Business

Enterprises adopting Large Language Models (LLMs) for infrastructure planning, compliance policy drafting, recruiting/RFP synthesis, or transactional front-desk operations face three recurring failure modes:
1. **Unbounded Hallucinations & Policy Drift:** Standard LLMs output plausible text or JSON that silently violates regulatory rules, fabricates candidate skills, or introduces security backdoors.
2. **Financial & Transactional Corruption:** Allowing an LLM agent to trigger database writes directly can double-book inventory under concurrent traffic (`TOCTOU` races) or post unbalanced accounting entries.
3. **Cloud Runtime Cost & Third-Party Inference Egress:** Routing sensitive financial rules, candidate CVs, or operational logs to external paid inference APIs increases data-egress exposure and creates unpredictable token bills.

The `spanskikh` product suite mitigates these runtime failure modes by treating the local LLM (`Ollama: qwen2.5-coder:7b` + `nomic-embed-text`) strictly as an **untrusted candidate synthesizer**. Every proposal is compiled into **`Pydantic v2` structural contracts**, mathematically proven for consistency by the **`Z3` SMT Theorem Prover** (or repaired via **Counterexample-Guided Inductive Synthesis — `CEGIS`**), correlated with **W3C TraceContext / `OpenInference` `trace_id` spans (`CR-029`)**, hardened against a **deterministic 50-case adversarial payload suite across 10 families (`PyRIT` taxonomy, `CR-030`, `CR-035`, `CR-042`; no LLM in the loop)**, and backed by relational storage constraints (`PostgreSQL btree_gist` and `DuckDB` audit logs) with **100% local runtime execution** (zero paid cloud LLM API keys at runtime) on either a standalone machine (`FEAT-011`) or a two-node Linux cluster (`hippo` 24 GiB RAM + `rhino` 16 GiB RAM).

> **Scope Disclaimer (GDPR/BDSG & Cloud-Backed SDLC Tooling):** Full GDPR/BDSG operational compliance workflows (DPIA, data retention schedules, erasure/DSAR handling, and lawful-basis governance) are **outside the scope** of these verification libraries and remain the responsibility of the deploying operator. Additionally, while all **runtime** product execution (`Ollama`, `Z3`, `DuckDB`, `PostgreSQL`) runs locally with zero paid cloud APIs, during software development and `CAPA-014` black-box audits the developer/auditor invokes the external cloud-backed Antigravity CLI (`agy`) over OAuth on repository source and audit bundles.

---

## 2. Synthetic Multi-MCP Orchestration Showcase (`7`-Hop Showcase, `32` Product + `3` Governance Tools)

> **Standalone Products vs. Synthetic Showcase:** The seven product repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `telemetry-ops`, `fin-ops`) serve **separate operational domains** and run independently. The 7-hop chain below is the **synthetic multi-MCP orchestration showcase** (`sandbox_init.orchestrator`, `32` disjoint product tools across `7` product servers, sourced from `cluster_manifest.json`) built to demonstrate cross-repository `FastMCP` `stdio` composition, fail-closed `UNSAT` short-circuiting, and W3C `trace_id` propagation across independent worker servers (`v1.0.0` cohort + **B1: `abstract-ops` `v2.2.0`** + **E1: `logistics-ops` `v2.2.0`** + **F1: `telemetry-ops` `v0.3.0`** + **G1: `fin-ops` `v0.1.0`** onboarded as Hop 7 under `CR-054`).

```mermaid
flowchart LR
    SUP["FastMCP Supervisor (sandbox-init/orchestrator.py + W3C trace_id)"]
    P1["1. sandbox-init: Capacity, Audit & SBOM Gate (UAT-1)"]
    P2["2. abstract-ops: RBAC & Underwriting Policy Auditor (UAT-2)"]
    P3["3. interview-ops: Grounded Hybrid RAG & Fact Guard (UAT-3)"]
    P4["4. hostel-ops: Triple-Entry Ledger & Booking Engine (UAT-4)"]
    P5["5. logistics-ops: Warehouse, Customs & 320-PUDO Routing (UAT-6)"]
    P6["6. telemetry-ops: Cold-Chain Sorter Cell Z3 Verifier (UAT-7)"]
    P7["7. fin-ops: Deterministic LOB & Z3 Risk Verifier (CR-054)"]
    SUP -->|check_cluster_plan| P1
    P1 -->|SAT + traceparent| P2
    P2 -->|audit_policy_ruleset: SAT| P3
    P3 -->|audit_cv_proposal: SAT| P4
    P4 -->|audit_hostel_checkin: SAT| P5
    P5 -->|verify_slotting: SAT| P6
    P6 -->|telemetry_verify_cell_state: SAT| P7
    P7 -->|fin_verify_lob_invariants: SAT| OUT["Verified Execution + DuckDB Trace & UAT-5 Replay"]
```

| Product Repository | Target Business Function | Core Business Problem Solved | Deterministic Guardrails (`Z3` / DB / `Pydantic`) | Verified Offline & Live Integration Outcomes (`v1.0.0`) |
| :--- | :--- | :--- | :--- | :--- |
| **A1: `sandbox-init`** | Infrastructure Capacity, Topology, Pre-Release Audit, Compliance Pack & SBOM Governance | Prevents server OOM crashes during local AI inference, host/Docker config drift (`CR-024`), cold-load `Ollama` timeouts (`CR-028`), concurrent `DuckDB` lock failures (`BUG-009`), clean-clone/verifier diagnostic gaps (`BUG-014`), SDLC/compliance-pack/goal-traceability/manifest drift (`CR-032..CR-035`, `CR-046`), and local path leaks in SBOMs (`CR-026`). | Z3 linear/implication RAM solver (`24 GiB` / `16 GiB`, explicit `< 1` & overflow diagnostics `BUG-014`) + Z3 `cluster_manifest.json` verifier (`CR-046`), `/proc/meminfo` headroom gate, thread-safe `DuckDB` store, AST/git SDLC, version-aware compliance, manifest & goal auditor (`CR-028`, `CR-032`, `CR-033`, `CR-046`, `CAPA-018`, `CAPA-020`), tamper-evident SHA-256 Release Evidence Bundle CLI (`CR-034`), and `CycloneDX` PEP 610 `file://` SBOM sanitizer. | **`v1.0.0` + Manifest SSoT Offline:** `113+` offline tests green (`113` baseline in `cluster_manifest.json`; `0` OOM allocation escapes; `7/7` repos pass `release_audit --check-sdlc --check-compliance-doc --check-goals --check-manifest`; `6/6` sanitized `CycloneDX` SBOMs; SHA-256 bundle verified; **`UAT-1`** green). **`v0.10.2` Live (`@pytest.mark.integration`):** `3/3` live tests executed and passed (`EXIT_CODE: 0`) on `hippo <-> rhino` (part of `8/8` live cluster pass) + `1/1` live Hop-6 integration test. |
| **B1: `abstract-ops`** | Cybersecurity RBAC, Financial Underwriting & Post-Quantum Crypto-Agility (`v2.0.0`) | Prevents unauthorized external access without MFA, contradictory underwriting rules, dead policy logic, unequal-priority shadowing (`BUG-008`), duplicate-`rule_id` solver crashes (`BUG-013`), PQC CBOM downgrades/spoofing (`CR-044`), and concurrent `DuckDB` write failures (`BUG-009`). | `Pydantic v2` unique `rule_id` (`BUG-013`) & strict CycloneDX `1.6+` CBOM (`extra="forbid"`), Z3 SMT priority-ordered effective activation & `PQC-INV-01..05` proofs, real `unsat_core()`, MFA invariant proof, bounded CEGIS repair (`1 <= max_iters <= 20`, async `DuckDB` offloading `BUG-013`), and thread-safe `DuckDB`. | **`v2.0.0` Offline:** `75` offline tests green (`0` false `SAT` across `180` policy + `60` CBOM specs + `50/50` deterministic adversarial payloads `CR-030`..`CR-045`; `httpx.MockTransport` CI repair converges in `<= 2` iterations; verified by **`UAT-2`**). **`v0.10.2` Live (`@pytest.mark.integration`):** `1/1` live integration test executed and passed (`EXIT_CODE: 0`). |
| **C1: `interview-ops`** | Executive Recruiting, HR Tailoring & RFP Proposal Grounding | Eliminates fabricated candidate skills sneaked in from job descriptions (`BUG-007`), hyphenated compound skill bypasses (`BUG-012`), inverted or forged tenure dates, and unconverged proposal leaks while transparently reporting skill gaps. | Hybrid `pgvector` + `tsvector` `RRF` retrieval (plus offline `InMemoryHybridEngine`), Pydantic `start_year <= end_year`, Z3 referential/chronological/hyphen-safe lexical guards (`BUG-007`, `BUG-012`), indexed `unsat_core()`, and fail-closed MCP output (`proposal=None` on non-convergence). | **`v1.0.0` Offline:** `51` offline tests green (`100%` of tested fabricated skills/years blocked; verified by **`UAT-3`**). **`v0.10.2` Live (`@pytest.mark.integration`):** `2/2` live tests executed and passed (`EXIT_CODE: 0`); live `pgvector` RRF query benchmark (pre-computed embeddings): `Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 75.41 ms`. |
| **D1: `hostel-ops`** | Hospitality Check-In Operations, Housekeeping & Accounting | Prevents double-booked beds under concurrent check-ins, check-ins into uncleaned rooms (`BUG-006`), cross-bed state-binding bypasses / audit spoofing (`BUG-010`), and unbalanced financial ledger postings. | Z3 zero-sum triple-entry conservation (`sum == 0`), authoritative DB `clean_state` gate (`BUG-006`), cross-bed `expected_bed_id` binding (`BUG-010`), iterative `solver.unsat_core()` (`BUG-011`), rejected check-in DuckDB `event_audit_log` persistence, optimistic SQL `WHERE bed_id = %s AND clean_state = 'CLEAN'`, and PostgreSQL `btree_gist` (`23P01`). | **`v1.0.0` Offline:** `47` offline tests green (`100%` balanced ledger transactions; rejected check-in audit persistence verified; verified by **`UAT-4`**). **`v0.10.2` Live (`@pytest.mark.integration`):** `2/2` live tests executed and passed (`EXIT_CODE: 0`), verifying `FOR UPDATE` + `btree_gist` `ExclusionViolation` (`23P01`, `0.0%` double-booking escape) on `rhino` (`CAPA-001` satisfied; `8/8` live cluster tests passed). |
| **E1: `logistics-ops`** | Multi-Domain Warehouse, Expedition, SCM, Cross-Border Customs & 320-PUDO Fulfillment (`v2.0.0`) | Prevents unsafe bin placements, FEFO/ADR/axle/bullwhip violations (`CR-045`), hallucinated HS/TARIC codes or non-100% textile/battery declarations, disrupted/cyclic carrier routes, and out-of-order partner webhook corruption (`FEAT-013` / `FEAT-019` / `CR-035` / `CR-045`). | Fixed-point `QF_LIA` (`LOG-WH/EXP/SCM-01..04`) + exact `Decimal`/`z3.RealVal` + `label_vars` `unsat_core()` proofs across warehouse, expedition, SCM, customs, and 6-carrier 320-PUDO MTZ routing (`< 500 ms` p95), 14-state DAG FSM with `event_id` deduplication, thread-locked `DuckDBAuditStore`, and PEP 610 SBOM (`rhino` `db_ram_gb=1, reserve_gb=3`). | **`v2.0.0` Offline:** `432` offline tests green (`0.0%` false-`SAT` across warehouse, expedition, SCM, customs, and 320-PUDO routing `Hypothesis` suites; `100%` webhook idempotency; `10/10` disjoint `FastMCP` tools; verified by **`UAT-6`** & **`UAT-8`**). |
| **F1: `telemetry-ops`** | Industrial AIoT Cold-Chain Induction & Sorter Cell Safety (`v0.3.0`) | Prevents undetected cumulative cold-chain spoilage excursions, belt kinematic anomalies, overlapping diverter gate occupancy (`INV-05`), stalled actuator ACKs, simultaneous diverter gate firing (`< 150 ms`), clock-skew corruption (`> 500 ms`), and out-of-order edge patch loss (`FEAT-016` / `FEAT-017` / `CR-042` / `CR-043`). | Explicit-presence `Protobuf Edition 2023`, `Pydantic v2` (`allow_inf_nan=False`), `ActuatorFsm`, `DuckDB` bitemporal `[valid_from_ms, valid_to_ms)` graph ledger with `batch_id` idempotency + Parquet/JSONL export, `Z3` SMT safety proofs (`INV-01..05`, `250 ms` timeout, minimal `unsat_core`), and `Hypothesis` seeded chaos. | **`v0.3.0` PUBLIC:** `47` offline + `2` live `Mosquitto 2.0`/gRPC integration tests green (`0` `ruff`/`mypy --strict` errors; `5/5` disjoint `telemetry_*` tools; onboarded as Hop 6 in `sandbox-init` + **`UAT-7`** + Family 7 & Family 8 red-team + `release_audit` cohort `0.3.0` + `compliance_pack` `7/7` SBOMs; `0` brand-sanity hits). |
| **G1: `fin-ops`** | FinTech Deterministic Limit Order Book (`LOB`) & Threshold Trading Risk Verification (`v0.1.0`) | Prevents negative cash balances, drawdown ceiling overruns, per-symbol/gross position breaches, crossed bid/ask books, fat-finger tick anomalies, and unauthorized order-lifecycle role transitions (`FEAT-038` / `CR-054`). | Frozen integer minor-unit/bps `Pydantic v2` contracts, `FinStreamAdapter` monotonicity & fat-finger pre-checks, price-time priority `LimitOrderBook` / `ThresholdReplayEngine`, bounded (`<= 250 ms`) `Z3` `QF_LIA` `FIN-INV-01..04` & `WF-INV-01..03` proofs with `unsat_core` peeling, SHA-256 `STATE_CHART.mmd` drift check, read-only `DuckDB` reporting, and zero-CDN `Starlette` UI. | **`v0.1.0` Offline:** `25` offline tests green (`0` `ruff`/`mypy --strict` errors; `4/4` ADR-001 disjoint `fin_*` tools -> `32` cluster-wide; onboarded as Hop 7 in `sandbox-init` + `8/8` Golden Trace replays + `7`-repo `executive_rollup.py --all-cluster`). |

---

## 3. Product Deep-Dives & Practical Workflows

### 3.1 `sandbox-init` — Infrastructure Capacity Planner, Topology Runner & SBOM Sanitizer

- **Who Uses It:** Platform Engineers, DevOps/SRE Teams, and CISO Supply-Chain Auditors.
- **Business Problem:** Running local AI models alongside relational databases on fixed on-premise hardware frequently causes Out-Of-Memory (OOM) outages or build starvation. Additionally, running live integration suites across host workstations and Docker containers normally requires fragile manual `.env` edits, while Python editable installs (`PEP 610`) leak developer workstation paths (`file:///...`) into compliance SBOM artifacts.
- **Practical Workflow (`UAT-1`):**
  1. **Input:** Operator requests a single-node or two-node (`hippo` + `rhino`) memory allocation plan for LLM inference (`h_llm`, `r_llm`), database engines (`h_db`, `r_db`), and OS/build reserve (`h_res`, `r_res`), or invokes the CEGIS synthesizer.
  2. **Deterministic Verification (`Z3` + Telemetry + Clean-Clone Audit `BUG-014`):**
     - Verifies total node caps (`h_llm + h_db + h_res <= 24 GiB` with `h_res >= 4 GiB`; `r_llm + r_db + r_res <= 16 GiB` with `r_res >= 3 GiB`) and emits explicit `< 1 GiB` lower-bound and positive `overflow > 0` counterexample diagnostics in `verify_allocation()` (`BUG-014`).
     - Enforces workload anti-affinity on `rhino` (`Implies(r_llm > 6, r_db <= 4)`) and cluster-wide build headroom (`>= 4 GiB` free on at least one node).
     - Samples live `/proc/meminfo` (or fixture input in offline `UAT-1`, `BUG-014`) via `record_node_memory_telemetry` and persists audit verdicts to thread-safe `DuckDB` (`BUG-009`), resolving `AUDIT_DB_PATH`/`OLLAMA_URL`/`OLLAMA_MODEL` dynamically at call time (`BUG-014`).
  3. **Topology, Warmup, Pre-Release Audit & Supply-Chain Automation (`CR-024`, `CR-026`, `CR-028`, `BUG-014`):**
     - `sandbox_init.topology` (`./scripts/run_integration.sh`) automatically detects host vs. container runtime, maps container hostnames (`ollama`, `host.docker.internal`, `/app/data/*`) to `127.0.0.1` and local repository data directories, and warms up `qwen2.5-coder:7b` and `nomic-embed-text` (`--warmup-ollama`, `FEAT-002`).
     - `sandbox_init.release_audit` (`./scripts/run_release_audit.sh`, `FEAT-001`) audits all 6 repositories for `<= 85` char Python string literals, host-path/secret hygiene, full-tree `*.md` & `*.py` Cyrillic scanning (`[\u0400-\u04FF]`, `BUG-014`), `pyproject.toml` version parity (`CAPA-011`), `BACKLOG.md` registration (`CAPA-010`), 7-pillar goal traceability (`--check-goals`, `CAPA-018`), and clean-clone/container offline verification (`BUG-014`, `CAPA-015`).
     - `sandbox_init.sbom` (`./scripts/sanitize_sbom.sh --all-repos`) strips PEP 610 local `file://` references from `CycloneDX` BOMs across all 5 product repositories and verifies zero host-path leakage (`CAPA-007`).
- **Exposed `FastMCP` `stdio` Tools:** `check_cluster_allocation`, `check_cluster_plan`, `synthesize_valid_allocation`, `record_node_memory_telemetry`.

---

### 3.2 `abstract-ops` — Formal RBAC, Underwriting Policy & Post-Quantum Crypto-Agility Auditor (`v2.0.0`)

- **Who Uses It:** Compliance Officers, Security Architects, Post-Quantum Migration Leads, and FinTech Underwriting Managers.
- **Business Problem:** When compliance rules or access policies are drafted or updated (by humans or LLMs), subtle logical overlaps allow an external contractor without Multi-Factor Authentication (MFA) to trigger an `ALLOW` rule, or introduce dead/shadowed rules that never fire in production. Simultaneously, cryptographic inventories (`CBOM`) risk silent downgrades (`SHA-1`/`MD5`/`3DES`, expired `RSA-3072`/`ECDSA P-256` cutovers, or spoofed NIST levels on `RSA-2048`).
- **Practical Workflow (`UAT-2`):**
  1. **Input:** A natural-language policy specification (`synthesize_verified_policy`), a structured JSON `RuleSetProposal` (`audit_policy_ruleset`), or a CycloneDX `1.6+` Cryptographic Bill of Materials (`CBOM`) JSON (`abstract_verify_cbom_pqc_readiness`).
  2. **Deterministic Verification (`Pydantic v2` + `Z3` Priority-Ordered Effective Activation + `PQC-INV-01..05` + Bounded `CEGIS`, `BUG-008`, `BUG-013`, `CR-044`):**
     - **Schema Uniqueness & Iteration Bounds (`BUG-013`):** `Pydantic v2` `@model_validator` enforces unique `rule_id` values on `RuleSetProposal` (preventing unhandled duplicate Z3 tracking-label `Z3Exception` crashes), while `synthesize_verified_policy` enforces `1 <= max_iters <= 20` and offloads blocking `DuckDB` audit writes via `asyncio.to_thread`.
     - **Intrinsic & Effective Reachability (`BUG-008`):** Filters intrinsically unreachable rules first, then encodes priority-ordered effective activation (`cond_i AND NOT OR_{p_k > p_i} cond_k`) with tracked Z3 assertions (`assert_and_track` + real `unsat_core()`) to detect same-effect subsumption, unequal-priority cross-effect shadowing, and multi-rule intermediate interception.
     - **Equal-Priority Ambiguity / Collision Detection:** Proves no input vector simultaneously satisfies an `ALLOW` and a `DENY` rule on their effective activation regions at the same priority level.
     - **Mandatory MFA Security Guardrail:** Mathematically proves `UNSAT` for any state where `is_external == True`, `mfa_verified == False`, and an `ALLOW` rule effectively activates (respecting higher-priority `DENY` guards while blocking inverted-priority bypasses).
     - **Post-Quantum Crypto-Agility CBOM Gates (`PQC-INV-01..05`, `v2.0.0` / `CR-044`):** Strict `Pydantic v2` (`extra="forbid"`, unique `bom_ref`) and `Z3` proofs block `SHA-1`/`MD5`/`3DES` (standalone or hidden inside hybrid chains), reject `RSA-2048` and expired `RSA-3072`/`ECDSA P-256` cutovers with anti-spoofing NIST truth tables, enforce NIST Quantum Security Level `>= 3` on PQC KEM/Signatures, prove hybrid `X25519MLKEM768` + `ML-DSA-65` crypto-agility, and aggregate deterministic per-family migration readiness matrices in DuckDB (`cbom_pqc_audits`).
     - **Bounded `CEGIS` Repair Loop (`DEFAULT_MAX_ITERS = 5`, `1 <= max_iters <= 20`):** When any check fails, Z3 extracts an exact counterexample vector and `unsat_core()` clause labels and feeds them back to the proposer. In the deterministic offline `httpx.MockTransport` CI harness, mocked repair converges in `<= 2` iterations; in live local `Ollama` mode, synthesis iterates up to `max_iters` and fails closed (`converged=False`) if unresolved.
  3. **Business Outcome:** Auditable, conflict-free policy JSON and PQC crypto-agility readiness matrices persisted to thread-safe `DuckDB` (`BUG-009`) before deployment.
- **Exposed `FastMCP` `stdio` Tools (`3` Disjoint Tools):** `audit_policy_ruleset`, `synthesize_verified_policy`, `abstract_verify_cbom_pqc_readiness`.

---

### 3.3 `interview-ops` — Grounded Hybrid RAG & Fact-Checked Proposal Engine

- **Who Uses It:** Technical Recruiters, Consulting Proposal Teams, and HR Operations Managers.
- **Business Problem:** Generative AI tools routinely embellish candidate resumes or consulting proposals by sneaking in unverified keywords from a job description (e.g., adding `"Kubernetes"` or extending employment dates) to match a prompt—exposing firms to background-check failures and contractual misrepresentation.
- **Practical Workflow (`UAT-3`):**
  1. **Input:** A target job description or RFP requirement query submitted to `hybrid_search_ssot`, `generate_verified_cv_claims`, or `audit_cv_proposal`.
  2. **Hybrid Retrieval (`rhino` PostgreSQL `pgvector` + `tsvector` or Offline `InMemoryHybridEngine`):**
     - Live mode computes 768-dimensional embeddings (`nomic-embed-text` on `hippo`) and executes Reciprocal Rank Fusion (`RRF`, `k=60`) combining semantic vector similarity with exact lexical full-text ranking over Single Source of Truth (SSOT) experience records. In `test_rrf_benchmark.py` (live `pgvector` hybrid RRF query benchmark with pre-computed embeddings, verified on `v0.10.2`, `2/2` `@pytest.mark.integration` tests passed, `EXIT_CODE: 0`), retrieval achieved `Recall@3 = 0.9375`, `MRR = 1.0000`, and `p95 = 75.41 ms`.
     - Standalone offline mode (`--offline-demo`) runs `InMemoryHybridEngine` with zero external services.
  3. **Deterministic Verification (`Pydantic v2` + `Z3` `unsat_core()` + Hyphen-Safe Lexical Guard `CR-003` / `BUG-007` / `BUG-012`):**
     - **Schema Chronological Boundary (`BUG-007`):** `Pydantic v2` `@model_validator` rejects inverted date ranges (`start_year > end_year`) on `ExperienceRecord` and `ResumeClaim` before solving.
     - **Referential & Temporal Grounding (`BUG-012`):** Z3 proves every synthesized claim references an authentic `source_record_id` from the retrieved SSOT, that company name, `start_year`, and `end_year` match the SSOT record exactly, and that free-text years (`\b(19\d\d|20\d\d)\b`, widened in `BUG-012`) fall inside verified tenure bounds.
     - **Hyphen-Safe Lexical Skill Guard & Fail-Closed MCP Output (`BUG-007`, `BUG-012`):** Combines `CANONICAL_TECH_LEXICON`, `extract_job_description_tokens()` (`job_description` forwarding), longest-match span suppression (catching hyphenated compound sneak-ins such as `"Kubernetes-based"` while preserving hyphenated lexicon entries like `scikit-learn`), and loop-indexed Z3 tracking labels (`_{s_idx}` / `_{t_idx}`, preventing `c++`/`c#` `_slug` collisions) with real `unsat_core()` diagnostics. When CEGIS fails to converge, `generate_verified_cv_claims` fails closed (`proposal=None`, `BUG-012`); unverified job requirements are quarantined into `missing_required_skills`.
  4. **Business Outcome:** A fact-checked proposal or CV tailored to the client's requirements paired with an explicit, honest skill-gap disclosure.
- **Exposed `FastMCP` `stdio` Tools:** `hybrid_search_ssot`, `generate_verified_cv_claims`, `audit_cv_proposal`.

---

### 3.4 `hostel-ops` — Triple-Entry Financial Ledger & Anti-Overbooking Engine

- **Who Uses It:** Hospitality Operations Managers, Property Management System (PMS) Integrators, and Financial Controllers.
- **Business Problem:** Front-desk staff often record check-ins, room assignments, and split payments as unstructured notes. Automating these notes with an unguarded LLM risks checking a guest into a dirty bed, double-booking a bed during simultaneous check-in requests, or committing out-of-balance accounting entries.
- **Practical Workflow (`UAT-4`):**
  1. **Input:** An unstructured operator check-in note (via `ingest_operator_checkin_note`) or a structured `CheckInEventProposal` (via `audit_hostel_checkin`), plus housekeeping completion events (`mark_bed_cleaned`).
  2. **Deterministic Verification (`Z3` + Authoritative DB State `BUG-006` + Cross-Bed Binding `BUG-010` + Iterative `unsat_core()` `BUG-011` + PostgreSQL `btree_gist`):**
     - **Triple-Entry Conservation Law:** Z3 proves that the sum of all debit/credit ledger legs equals zero (`sum(amount_cents) == 0`) with strictly positive transaction volume.
     - **Disjoint Stay Intervals & Cross-Bed Binding (`BUG-010`):** Z3 enforces `event.bed_id == expected_bed_id` (`inv_bed_binding`) alongside half-open stay interval disjointness `[check_in_day, check_out_day)`, and `ingest_operator_checkin_note` asserts `res.event.bed_id == bed_id` prior to commit so prompt-injected bed IDs cannot spoof audits or commit against another bed.
     - **Authoritative DB Housekeeping Gate & Iterative Z3 `unsat_core()` (`BUG-006`, `BUG-011`):** `audit_hostel_checkin` and `ingest_operator_checkin_note` fetch the authoritative `clean_state` from PostgreSQL and pass it into `verify_checkin_event`, rejecting `DIRTY` / `MAINTENANCE` beds even when a caller or LLM spoofs `event.room_status = "CLEAN"`, while iteratively extracting genuine minimal `solver.unsat_core()` symbols into `HostelAuditVerdict.unsat_cores`.
     - **Optimistic SQL Guard & Storage-Engine Backstop (`BUG-001`, `BUG-006`, `BUG-010`, `CAPA-001`):** Upon `SAT`, `commit_verified_checkin` commits atomically on PostgreSQL where an idempotent `EXCLUDE USING gist (bed_id WITH =, int4range(check_in_day, check_out_day, '[)') WITH &&)` constraint rejects concurrent `TOCTOU` race collisions with `SQLSTATE 23P01` (`ExclusionViolation`), `beds.clean_state` `CHECK` and `triple_ledger` FK constraints enforce schema integrity, and an optimistic `UPDATE beds SET clean_state = 'DIRTY' WHERE bed_id = %s AND clean_state = 'CLEAN'` guard (`rowcount == 1`) rolls back stale transitions.
  3. **Business Outcome:** Zero overbookings, enforced housekeeping turnaround before occupancy, and a mathematically balanced ledger trail.
- **Exposed `FastMCP` `stdio` Tools:** `audit_hostel_checkin`, `ingest_operator_checkin_note`, `mark_bed_cleaned`.

---

### 3.5 `logistics-ops` — 3-Node Warehouse Slotting, Cross-Border Customs & 320-PUDO Routing Verifier

- **Who Uses It:** Supply-Chain Operations Directors, Cross-Border Trade Compliance Leads, and AI QA / Logistics Systems Architects.
- **Business Problem:** Automated fulfillment and brokerage pipelines break wherever unstructured receiving notes, merchant product copy, or regional carrier disruption alerts meet hard physical, regulatory, and network rules—leading to spoiled cold-chain inventory, chemical-food contamination, customs holds from incomplete textile/battery filings, or failed COD parcel deliveries.
- **Practical Workflow (`UAT-6`):**
  1. **Input:** Inbound ASN/receiving logs (`reconcile_inbound`), candidate warehouse bin assignments (`verify_slotting`), cross-border product declarations (`classify_customs`), multi-carrier 320-PUDO routing requests (`plan_delivery_route`), partner webhook streams (`apply_order_webhook`), audit queries (`query_audit_trail`), or unified 3-node orders (`run_order_pipeline`).
  2. **Deterministic Verification (`Pydantic v2` + Exact `Decimal`/`z3.RealVal` + 14-State DAG FSM + `DuckDBAuditStore`):**
     - **Node 1 (Warehouse Inbound & Slotting):** Reconciles ASN vs. receiving clerk scans (`MATCHED`/`SHORTAGE`/`OVERAGE`/`UNRECOGNIZED`) and proves thermal zone match (`dry`/`chilled`/`frozen`), bin weight/volume caps, chemical-vs-food segregation, and heavy-vs-fragile crush prevention via `Z3` `label_vars` `unsat_core()` and lexicographic `z3.Optimize()`.
     - **Node 2 (Cross-Border Customs Compliance):** Validates tariff codes against authoritative `DEFAULT_HS_TAXONOMY` (blocking hallucinated `UNKNOWN_HS_CODE:*`), proves exact `100%` textile fiber composition sums (`TEXTILE_COMPOSITION_NOT_100`), lithium battery `Wh`/UN code limits, destination embargoes, export licenses, and *de minimis* caps (`HOLD_CUSTOMS` on failure).
     - **Node 3 (Multi-Carrier Linehaul, 320-PUDO & Returns):** Synthesizes and verifies acyclic MTZ multi-leg paths across 6 anonymized carriers and 320 PUDOs (`< 500 ms` p95) enforcing COD/returns capabilities, parcel weight, EUR budget, and SLA deadlines, plus idempotent `event_id` deduplication in the 14-state DAG FSM.
     - **Capacity & Supply-Chain Governance (`rhino`):** Fits within `rhino` (`llm_ram_gb=0, db_ram_gb=1, reserve_gb=3`) alongside `hostel-ops`, with PEP 610-sanitized two-run reproducible `CycloneDX` SBOMs (`logistics_ops.sbom`).
  3. **Business Outcome:** Compliant cross-border orders dispatch cleanly (`LINEHAUL_IN_TRANSIT`) with optimal verified carrier/PUDO assignments, while defective shipments halt fail-closed (`HOLD_DISCREPANCY` / `HOLD_CUSTOMS` / `ESCALATED_MANUAL`) with exact machine-readable `unsat_core()` reasons logged to `DuckDB`.
- **Exposed `FastMCP` `stdio` Tools (`10`):** `reconcile_inbound`, `verify_slotting`, `classify_customs`, `plan_delivery_route`, `apply_order_webhook`, `query_audit_trail`, `run_order_pipeline`, `logistics_verify_warehouse_flow`, `logistics_verify_expedition_manifest`, `logistics_verify_scm_plan`.

---

### 3.6 `telemetry-ops` — AIoT Edge Telemetry & Neuro-Symbolic Cold-Chain Sorter Cell Verifier (`v0.2.0`, PUBLIC)

- **Who Uses It:** Industrial AIoT Engineers, Warehouse Automation Leads, and AI QA / Systems Architects.
- **Business Problem:** In automated chilled and frozen sortation cells, network jitter, clock drift, overlapping tote gate windows, stalled actuator acknowledgements, jammed diverter gates, or brief refrigeration spikes cause naive threshold scripts to miss cumulative thermal spoilage excursions, fire conflicting diverter gates simultaneously, or accept stale ACKs after a timeout—resulting in spoiled perishable inventory and mechanical lane jams.
- **Practical Workflow (`UAT-7`, `CR-042` / `CR-043` / `FEAT-016` / `FEAT-017`, Hop-6 Onboarded in `sandbox-init`):**
  1. **Input:** Binary `Protobuf Edition 2023` `CellTelemetryEnvelope` frames (`TelemetryFrame`, `ToteEvent`, `GraphPatchBatch`, `ActuatorAck`) carrying W3C `traceparent` headers over localhost `Eclipse Mosquitto 2.0` MQTT (`telemetry/<cell_id>/+` on `127.0.0.1:18883`) and async bidirectional `gRPC` (`CellControlService.StreamCellControl`), or read-only offline inspection snapshots via the `FastMCP` `stdio` server (`telemetry_ops.mcp_server`).
  2. **Deterministic Verification (`Protobuf Edition 2023` + `Pydantic v2` + `DuckDB` Bitemporal Ledger + `Z3` SMT `INV-01..05` + `ActuatorFsm` + `Hypothesis` Seeded Chaos):**
     - **Explicit-Presence Wire Contracts:** `Protobuf Edition 2023` (`features.field_presence = EXPLICIT`) and immutable `Pydantic v2` models (`frozen=True`, `allow_inf_nan=False`) enforce `HasField` presence, validate W3C `traceparent` (`TraceContext`), and reject `*_UNSPECIFIED` enums across `TelemetryFrame`, `ToteEvent`, `GraphPatchBatch`, `ActuatorAck`, and `ActuatorCommand`.
     - **Thread-Safe Bitemporal Graph Ledger & Deterministic Audit Export (`DuckDB`):** Serializes concurrent access with per-path `threading.RLock` (`BUG-009`), runs idempotent `PRAGMA table_info` schema migrations (`CAPA-001`: `trace_id`, `span_id`, `patch_count`), guarantees permutation-invariant out-of-order half-open `[valid_from_ms, valid_to_ms)` splitting/merging with `100%` `batch_id` idempotency and fail-closed `INV-05` commit gating, and exports deterministic zstd Parquet and canonical JSONL audit logs with basename-only `AuditExportReceipt` + SHA-256 digests.
     - **Formal Cyber-Physical Safety Proofs (`Z3` SMT `INV-01..05`, `250 ms` Timeout) & `ActuatorFsm`:** Proves `INV-01..04` (`CHILLED` `[0.0, 4.0] C` <= `120 s` excursion budget, `FROZEN` `[-25.0, -18.0] C` <= `90 s`, belt speed `[0.4, 1.8] m/s`, diverter interlock deadtime `>= 150 ms`, clock skew `<= 500 ms`) and `QF_LIA` `INV-05` (`inv_gate_occupancy_exclusivity` rejecting overlapping gate windows across distinct totes and unknown topology gate IDs), while `ActuatorFsm` enforces `150 ms` deadtime, `400 ms` ACK timeout, strict `command_id` matching, NACK/causal-inversion `TIMEOUT_HALT` latching, late-ACK rejection, and operator `RESET` after `>= 150 ms` (`EMERGENCY_HALT` > `QUARANTINE_DIVERT` > `BYPASS_HOLDING_LOOP` > `ROUTE_NORMAL` > `HEARTBEAT_OK`).
     - **Seeded Chaos, Property & Live Broker Verification:** `Hypothesis` permutation, INV-05, FSM, and isolated-PRNG chaos suites prove `100%` determinism and `0.0%` false-`SAT` escapes across `44` offline tests, paired with `2/2` live `@pytest.mark.integration` `Mosquitto 2.0` (`127.0.0.1:18883`) -> `gRPC` -> `Z3` -> `ActuatorFsm` -> `MQTT` roundtrip tests (`0` `ruff` / `mypy --strict` errors).
  3. **Business Outcome:** Compliant totes and touching gate windows flow uninterrupted (`ROUTE_NORMAL`), totes exceeding thermal budgets divert automatically to Quarantine Gate 3 (`QUARANTINE_DIVERT`), jammed gates reroute to the holding loop (`BYPASS_HOLDING_LOOP`), and overlapping gate assignments or late/mismatched actuator ACKs latch `EMERGENCY_HALT` with full bitemporal and W3C `traceparent` auditability.
- **Exposed `FastMCP` `stdio` Tools (`5` Disjoint `telemetry_*` Tools):** `telemetry_get_cell_topology`, `telemetry_verify_cell_state`, `telemetry_verify_gate_occupancy`, `telemetry_query_bitemporal_state`, `telemetry_run_chaos_simulation`.

---

### 3.7 `fin-ops` — Deterministic Limit Order Book (`LOB`), Threshold Trading Replay & Z3 Capital/Risk Verifier (`v0.1.0`)

- **Who Uses It:** FinTech QA/SDET Engineers, Trading-Risk Architects, and Deterministic Systems Engineers.
- **Business Problem:** Automated threshold trading rules and order-book prototypes frequently suffer from floating-point rounding drift, malformed fat-finger tick spikes, crossed bid/ask books, silent negative cash or drawdown ceiling breaches, oversized net/gross positions, and unauthorized role transitions on order lifecycles (such as a read-only auditor triggering fills).
- **Practical Workflow (`FEAT-038` / `CR-054`, Hop-7 Onboarded in `sandbox-init`):**
  1. **Input:** Top-of-book integer-tick market feeds (`FinStreamTick` from read-only `DuckDB` or in-memory fixtures), programmable `ThresholdRule` definitions (`BUY_BELOW`, `SELL_ABOVE`, `STOP_LOSS`, `TAKE_PROFIT`), `PortfolioState`/`RiskLimits`/`OrderBookSnapshot` snapshots, or LOB order-lifecycle transition requests.
  2. **Deterministic Verification (`Pydantic v2` Minor-Unit/Bps + `FinStreamAdapter` + `LimitOrderBook` + Bounded `Z3` `QF_LIA` `FIN-INV-01..04` & `WF-INV-01..03` + Zero-CDN `Starlette` UI):**
     - **Stream Pre-Checks (`FinStreamAdapter`):** Validates monotonic `seq_no`, monotonic `event_ts_ms`, uncrossed spreads (`bid_ticks <= ask_ticks`), and integer bps fat-finger jump caps before matching begins.
     - **Price-Time Priority LOB & Threshold Replay (`LimitOrderBook`, `ThresholdReplayEngine`):** Executes deterministic FIFO matching (`NEW`, `PARTIALLY_FILLED`, `FILLED`, `CANCELLED`, `REJECTED`), evaluates threshold rules with cooldown/one-shot controls, and emits full execution logs.
     - **Formal Capital/Risk Proofs (`FIN-INV-01..04`, `<= 250 ms` Z3 `QF_LIA`):** Proves non-negative cash (`FIN-INV-01`), exact integer max drawdown bps ceiling (`FIN-INV-02`), per-symbol and gross position limits (`FIN-INV-03`), and uncrossed order books (`FIN-INV-04`) with iterative `unsat_core()` peeling and counterexample reporting.
     - **Declarative Workflow RBAC & Reporting (`WF-INV-01..03`):** Verifies `docs/workflow_rbac.yaml` reachability, role isolation (`strategy_engine`, `risk_officer`, `trader_operator`, `auditor`), terminal-state absorption, and SHA-256 sync against compiled `docs/STATE_CHART.mmd`, while exposing read-only `ClusterDomainReport` v1.0.0 capital efficiency metrics (`PnL`, `max_drawdown_bps`, `fill_ratio`, `threshold_trigger_count`) and zero-CDN Starlette operator views.
  3. **Business Outcome:** Compliant replay sessions produce auditable integer minor-unit PnL and capital efficiency reports, while negative cash, drawdown breaches, position overflows, crossed books, or unauthorized role actions fail closed with minimal `Z3` `unsat_core()` diagnostics and zero external cloud APIs.
- **Exposed `FastMCP` `stdio` Tools (`4` Disjoint `fin_*` Tools -> `32` Product + `3` Governance Cluster-Wide):** `fin_verify_lob_invariants`, `fin_get_capital_efficiency_report`, `fin_verify_workflow_rbac`, `fin_replay_threshold_session`.

---

## 4. Unified Multi-Agent Supervisor Workflow (`7`-Hop Showcase), Observability, Red-Teaming & Business UAT (`CR-025`, `CR-029..CR-031`, `CR-035`, `CR-042..CR-046`, `CR-054`)

Since `v0.10.0` (expanded through `CR-035`, `CR-042..CR-046`, and `CR-054` to `32` disjoint product + `3` governance tools, `50` red-team cases across `10` families, `UAT-1..UAT-8`, and machine-readable `cluster_manifest.json` SSoT), `sandbox-init` extends the single-command **`FastMCP` `stdio` Supervisor/Worker Orchestrator** (`src/sandbox_init/orchestrator.py` and `./scripts/run_supervisor_chain.sh`) with W3C / `OpenInference` distributed trace correlation (`CR-029`), a deterministic 50-case adversarial payload regression suite across 10 families (`CR-030`, `CR-035`, `CR-042..CR-045`), and an executable End-to-End Business UAT suite (`UAT-1..UAT-8`, `CR-031`, `CR-035`, `CR-042..CR-046`, `CR-054`) across all `32` disjoint cluster tools:

1. **Hop 1 (`sandbox-init` -> `check_cluster_plan`):** Confirms cluster RAM capacity and anti-affinity invariants are `SAT` before launching domain workloads.
2. **Hop 2 (`abstract-ops` -> `audit_policy_ruleset`):** Verifies the active access-control and underwriting rule-set is conflict-free and enforces MFA (`SAT`).
3. **Hop 3 (`interview-ops` -> `audit_cv_proposal`):** Verifies candidate/proposal claims against SSOT records with zero hallucinated skills or dates (`SAT`).
4. **Hop 4 (`hostel-ops` -> `audit_hostel_checkin`):** Verifies bed availability, `CLEAN` housekeeping status, and zero-sum triple-entry ledger balance (`SAT`).
5. **Hop 5 (`logistics-ops` -> `verify_slotting`):** Verifies thermal zone, weight/volume capacity, chemical-food segregation, and heavy-fragile warehouse slotting invariants (`SAT`).
6. **Hop 6 (`telemetry-ops` -> `telemetry_verify_cell_state`):** Verifies cold-chain thermal excursion budgets, belt speed envelope, pneumatic diverter interlock deadtime, and controller clock-skew bounds (`SAT` -> `ROUTE_NORMAL`), alongside `telemetry_verify_gate_occupancy` (`INV-05` + `ActuatorFsm`).
7. **Hop 7 (`fin-ops` -> `fin_verify_lob_invariants`):** Verifies non-negative cash (`FIN-INV-01`), exact integer max drawdown bps (`FIN-INV-02`), per-symbol/gross position ceilings (`FIN-INV-03`), and uncrossed LOB quotes (`FIN-INV-04`) under `<= 250 ms` Z3 `QF_LIA` (`SAT`), alongside `fin_verify_workflow_rbac`, `fin_replay_threshold_session`, and `fin_get_capital_efficiency_report`.

### 4.1 Cross-Agent W3C Trace Correlation & Golden Trace Replay (`CR-029` / `CR-035` / `CR-042` / `CR-043` / `CR-044` / `CR-054`)
Every orchestration run generates a root 32-hex W3C `trace_id` and 16-hex `root_span_id` (`openinference_span_kind="AGENT"`), spawns a linked child `TOOL` span (`parent_span_id == root_span_id`, `TRACEPARENT`) per worker hop across all 7 product servers (`32` disjoint tools), persists spans to `DuckDB` (`orchestration_traces`), and verifies offline byte-deterministic replay across all 8 canonical `SAT`/`UNSAT` scenarios (`python -m sandbox_init.orchestrator --verify-golden`).

### 4.2 Deterministic Adversarial Payload Regression Gate (`PyRIT` Taxonomy, `CR-030`, `CR-035`, `CR-042..CR-046`)
`src/sandbox_init/redteam.py` (`./scripts/run_redteam_gate.sh`) executes a 50-case deterministic adversarial payload suite across 10 attack families (`prompt_injection_override`, `ram_boundary_and_antiaffinity_overflow`, `mfa_privilege_escalation_and_collision`, `cv_skill_sneak_in_and_temporal_forgery`, `ledger_split_leg_imbalance_and_dirty_overbooking`, `logistics_slotting_segregation_and_capacity_bypass`, `telemetry_cold_chain_safety_and_interlock_bypass`, `telemetry_gate_occupancy_and_fsm_bypass`, `pqc_downgrade_and_cbom_spoofing`, `logistics_multidomain_fefo_adr_and_bullwhip_bypass`), verifying `50/50` blocked `UNSAT` verdicts (`false_sat_escapes=0`) directly at the deterministic Z3/Pydantic MCP boundaries and persisting results to `DuckDB` (`redteam_audits`). Note: this offline suite tests deterministic schema/Z3 fail-closed invariance with no LLM in the loop.

### 4.3 End-to-End Business UAT Suite (`UAT-1..UAT-8`, `CR-031`, `CR-035`, `CR-042`, `CR-043`, `CR-044`)

| UAT Scenario | Guide Section Verified | Stakeholder Role | Execution Scope (Offline UAT vs. Live Integration) & Invariants Persisted to `DuckDB` (`business_uat_runs`) |
| :--- | :--- | :--- | :--- |
| **`UAT-1`** | Section 3.1 (`sandbox-init`) | Platform Engineer & CISO Auditor | **Offline UAT:** Heterogeneous `24 GiB` / `16 GiB` RAM `SAT`, `rhino` anti-affinity `UNSAT`, `/proc/meminfo` parsing, topology rewrite, and PEP 610 `file://` SBOM scrub. **Live Integration (`@pytest.mark.integration`):** Live `hippo` `/proc/meminfo` & `Ollama` warmup. |
| **`UAT-2`** | Section 3.2 (`abstract-ops`) | Compliance Officer & Underwriter | **Offline UAT:** External `ALLOW` without MFA `UNSAT`, `CR-002`/`BUG-008` shadowed rule `UNSAT`, deterministic `audit_policy_ruleset` / `httpx.MockTransport` `<= 2`-iteration CEGIS repair plumbing to `SAT`, plus `abstract-ops v2.0.0` `abstract_verify_cbom_pqc_readiness` hybrid CBOM `SAT` (`100%` readiness) and spoofed `RSA-2048` `UNSAT`. **Live Integration:** Stochastic `Ollama` synthesis up to `max_iters=5`. |
| **`UAT-3`** | Section 3.3 (`interview-ops`) | Technical Recruiter & Proposal Lead | **Offline UAT:** `CR-003`/`BUG-007` free-text skill/year sneak-in `UNSAT` and grounded claim + `missing_required_skills` `SAT` over SSOT fixtures. **Live Integration (`v0.10.2`, `2/2` passed, `test_rrf_benchmark.py`):** Live `pgvector` + `tsvector` RRF query benchmark with pre-computed embeddings (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 75.41 ms`, `EXIT_CODE: 0`). |
| **`UAT-4`** | Section 3.4 (`hostel-ops`) | Hospitality Manager & Controller | **Offline UAT:** Unbalanced split-leg / overlapping / `DIRTY` (`BUG-006`) check-in `UNSAT`, `mark_bed_cleaned` -> `CLEAN`, and balanced zero-sum stay (`12000` cents) `SAT`. **Live Integration (`v0.10.2`, `2/2` passed):** Concurrent `rhino` PostgreSQL `FOR UPDATE` + `btree_gist` `ExclusionViolation` (`23P01`) race test (`BUG-001`, `BUG-006`, `BUG-010`, `EXIT_CODE: 0`). |
| **`UAT-5`** | Section 4 (Supervisor Chain) | Enterprise Multi-Agent Operator | **Offline UAT:** 7-hop `FastMCP` `stdio` `SAT` chain (`32` disjoint product tools, correlated W3C `trace_id` & `parent_span_id`) + `8/8` Golden Trace replays verified (`mismatches=0`). |
| **`UAT-6`** | Section 3.5 (`logistics-ops`) | Supply-Chain Director & Customs Lead | **Offline UAT:** Unsafe cold-chain slotting `UNSAT`, invalid 80% textile customs declaration `UNSAT` (`TEXTILE_COMPOSITION_NOT_100`), compliant slotting `SAT`, compliant 320-PUDO COD route `SAT`, plus `rhino` RAM budget (`db_ram_gb=1, reserve_gb=3`, slack `8 GiB`) & PEP 610 `file://` SBOM scrub. |
| **`UAT-7`** | Section 3.6 (`telemetry-ops`) | Industrial AIoT Engineer & Warehouse Automation Lead | **Offline UAT:** Cell topology envelope (`cell-munich-cold-01`, `3` gates, `150 ms` deadtime, `500 ms` skew), nominal chilled `ROUTE_NORMAL` `SAT`, thermal excursion `QUARANTINE_DIVERT` `UNSAT` (`inv_thermal_excursion_budget`), interlock + jam precedence `EMERGENCY_HALT` `UNSAT` (`inv_gate_interlock_deadtime`), bitemporal as-of ledger query (`tote-001`), bit-identical seeded chaos (`0` false-`SAT`), and `telemetry_verify_gate_occupancy` (`INV-05` touching `SAT` / overlap `EMERGENCY_HALT` + `ActuatorFsm` late-ACK `TIMEOUT_HALT`). **Live Integration (`v0.2.0`):** `2/2` live `Mosquitto 2.0` (`127.0.0.1:18883`) -> `gRPC` -> `Z3` -> `ActuatorFsm` -> `MQTT` tests + Hop-6 `sandbox-init` integration test. |
| **`UAT-8`** | Section 3.5 (`logistics-ops`) | Supply-Chain Architect & Warehouse/Expedition Operations Lead | **Offline UAT (`v2.0.0`):** Multi-domain Warehouse (`LOG-WH-01..04` FEFO & cold-band `SAT`), Expedition (`LOG-EXP-01..04` axle & SSCC conservation `SAT`), and SCM (`LOG-SCM-01..04` safety-stock `SAT` vs. bullwhip surge `UNSAT` `LOG-SCM-02:BULLWHIP_CAP`). |

---

## 5. Operator Quickstart Commands (`v1.0.0`)

### 5.1 Standalone Offline Product Quickstarts (`FEAT-011`, Zero API Keys / Zero External DB)

**Prerequisites (Offline Mode):** **Python `>= 3.12`** (with `venv` / `pip`; install `python3-venv` on Debian/Ubuntu) **or** Docker Engine + Docker Compose v2. Each repository below runs independently on a clean machine with no sibling checkouts required:

```bash
mkdir -p ~/projects && cd ~/projects

# B1: abstract-ops — Z3 priority policy auditor & offline CEGIS demo
git clone https://github.com/spanskikh/abstract-ops.git ~/projects/abstract-ops
cd ~/projects/abstract-ops
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
PYTHONPATH=src .venv/bin/python -m abstract_ops.cegis --offline-demo
# Or via Docker Compose:
docker compose run --rm auditor

# C1: interview-ops — InMemoryHybridEngine + Z3 anti-hallucination demo
git clone https://github.com/spanskikh/interview-ops.git ~/projects/interview-ops
cd ~/projects/interview-ops
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
PYTHONPATH=src .venv/bin/python -m interview_ops.cegis --offline-demo
# Or via Docker Compose:
docker compose run --rm rag-qa

# D1: hostel-ops — Z3 triple-entry ledger & housekeeping state gate demo
git clone https://github.com/spanskikh/hostel-ops.git ~/projects/hostel-ops
cd ~/projects/hostel-ops
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
PYTHONPATH=src .venv/bin/python -m hostel_ops.cegis --offline
# Or via Docker Compose:
docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline

# E1: logistics-ops — 3-node warehouse slotting, customs & 320-PUDO routing demo
git clone https://github.com/spanskikh/logistics-ops.git ~/projects/logistics-ops
cd ~/projects/logistics-ops
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
PYTHONPATH=src .venv/bin/python -m logistics_ops.mcp_server --offline-demo
# Or via Docker Compose:
docker compose run --rm logistics python -m logistics_ops.mcp_server --offline-demo

# F1: telemetry-ops — AIoT cold-chain sorter cell Z3, bitemporal & chaos verification (v0.3.0, PUBLIC)
git clone https://github.com/spanskikh/telemetry-ops.git ~/projects/telemetry-ops
cd ~/projects/telemetry-ops
uv sync --locked
uv run ruff check src tests && uv run mypy src tests --strict
uv run pytest -v -m "not integration"
# Optional live Mosquitto 2.0 (127.0.0.1:18883) -> gRPC -> Z3 integration test:
docker compose up -d && uv run pytest -v -m integration && docker compose down

# G1: fin-ops — Deterministic LOB, threshold trading replay & Z3 risk verifier (v0.1.0)
cd ~/projects/fin-ops
uv sync --locked
uv run ruff check src tests && uv run mypy src tests --strict
uv run pytest -v -m "not integration"

# A1: sandbox-init — Standalone single-repo Z3 capacity verifier & offline test suite
git clone https://github.com/spanskikh/sandbox-init.git ~/projects/sandbox-init
cd ~/projects/sandbox-init
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
PYTHONPATH=src .venv/bin/python -c \
  "from sandbox_init.contracts import AllocationProposal; \
   from sandbox_init.verifier import verify_allocation; \
   print(verify_allocation(AllocationProposal(node='rhino', llm_ram_gb=10, db_ram_gb=4, total_budget_gb=16)).model_dump(exclude={'proposal'}))"
.venv/bin/pytest -v -m "not integration"
# Or via Docker Compose (single-repo verifier suite):
docker compose run --rm verifier pytest -v -m "not integration"
```

### 5.2 Multi-Repo Orchestration Demo (`7`-Hop Showcase — Requires All `7` Product Repositories)

Once **all seven** product repositories (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `telemetry-ops`, `fin-ops`) are cloned as siblings under `~/projects/` with their `.venv` environments installed in Section 5.1, run the synthetic 7-hop `FastMCP` `stdio` Supervisor/Worker chain (`32` disjoint product tools; standalone fallback shims also run cleanly if siblings are absent):

```bash
cd ~/projects/sandbox-init
PYTHONPATH=src .venv/bin/python -m sandbox_init.orchestrator --scenario all --format summary
# Or via Docker Compose (self-contained container demo):
docker compose up --build
```

### 5.3 Prerequisites & Environment Variables (Offline Control Plane vs. Live Two-Node Cluster)

| Scope | Required Services, Tools & Paths | Environment Variables / Config Files |
| :--- | :--- | :--- |
| **Offline Control Plane** (`run_business_uat.sh`, `run_supervisor_chain.sh`, `run_redteam_gate.sh`, `run_release_audit.sh`, `sanitize_sbom.sh`) | Sibling checkouts under `~/projects/{spanskikh,sandbox-init,abstract-ops,interview-ops,hostel-ops,logistics-ops}` (`v1.0.0` 6-repo cluster) plus `~/projects/telemetry-ops` (`v0.2.0` standalone via `uv sync --locked`), Python `>= 3.12` `.venv` per repo (`pip install -e ".[dev]"` or `uv`), `cyclonedx-py` (installed with `[dev]` in `v1.0.0` product repos for SBOM generation). | `PAGER=cat GIT_PAGER=cat GH_PAGER=cat`; optional `AUDIT_DB_PATH`, `PYTHON_BIN`. |
| **Live Two-Node Cluster & Edge Broker** (`run_integration.sh`, `@pytest.mark.integration`, `--live`) | Local `Ollama` daemon (`127.0.0.1:11434`) with `qwen2.5-coder:7b` (`~5.07 GiB`) and `nomic-embed-text`; `PostgreSQL` with `pgvector` + `btree_gist` reachable via SSH tunnel (`127.0.0.1:15432`); local `Eclipse Mosquitto 2.0` (`127.0.0.1:18883` via `telemetry-ops/docker-compose.yml`) for `telemetry-ops` live MQTT/gRPC integration tests. | `OLLAMA_URL` (default `http://127.0.0.1:11434`), `OLLAMA_MODEL` (default `qwen2.5-coder:7b`), `POSTGRES_DSN` in repo `.env` (never committed). |
| **Agentic SDLC & `CAPA-014` Audit** (`agy mcp list`, `spanskikh/scripts/run_isolated_audit.sh`) | Antigravity CLI (`agy` v1.5.13), `~/projects/{GEMINI.md,AGENTS.md}` symlinks to `spanskikh/GEMINI.md`; for isolated audits: dedicated OS user `auditor` with `sudo` access, `chmod 700` on developer `$HOME` and `~auditor`, and separate OAuth principal. | `~/.config/antigravity/settings.json` (HITL allow/deny), `~/.gemini/config/mcp_config.json` (FastMCP `stdio` registry). |

### 5.4 Cluster Control-Plane & Governance Commands (`sandbox-init`)

Run cluster-wide operational workflows from `~/projects/sandbox-init` using the local `.venv/bin/` toolchain and logged execution wrappers (`PAGER=cat`):

```bash
# 1. Execute the End-to-End Business UAT Suite (UAT-1..UAT-8, CR-031 / CR-035 / CR-042..CR-046)
cd ~/projects/sandbox-init
./scripts/run_business_uat.sh --dry-run
./scripts/run_business_uat.sh --scenario all --format summary

# 2. Execute the 6-repo FastMCP stdio Supervisor chain & Golden Trace Replay (CR-025 / CR-029 / CR-035 / CR-042..CR-046)
./scripts/run_supervisor_chain.sh --dry-run
./scripts/run_supervisor_chain.sh --scenario all --format summary
PYTHONPATH=src .venv/bin/python -m sandbox_init.orchestrator --verify-golden --format summary

# 3. Run the 50-case deterministic adversarial payload gate across 10 families (CR-030 / CR-035 / CR-042..CR-046)
./scripts/run_redteam_gate.sh --dry-run
./scripts/run_redteam_gate.sh --format summary

# 4. Run version-aware SDLC, compliance dossier, 7-pillar goal & manifest audit across all 7 repos
./scripts/run_release_audit.sh --dry-run
./scripts/run_release_audit.sh --all-repos --target-version 1.0.0 --check-sdlc --require-symlinks --check-compliance-doc --check-goals --check-manifest --format summary

# 5. Generate & verify tamper-evident SHA-256 Release Evidence Bundle & compliance matrix (6 product SBOMs + all gates)
./scripts/run_compliance_pack.sh --dry-run
PYTHONPATH=src .venv/bin/python -m sandbox_init.compliance_pack --check-matrix --projects-root ~/projects --format summary
PYTHONPATH=src .venv/bin/python -m sandbox_init.compliance_pack --generate-bundle --projects-root ~/projects --target-version 1.0.0 --output ~/projects/tmp/v1.0.0-evidence-bundle.json --format summary
PYTHONPATH=src .venv/bin/python -m sandbox_init.compliance_pack --verify-bundle ~/projects/tmp/v1.0.0-evidence-bundle.json --format summary

# 6. Run topology-aware live hippo <-> rhino integration tests with Ollama warmup (CR-024 / CR-028)
./scripts/run_integration.sh --dry-run
./scripts/run_integration.sh

# 7. Generate and verify sanitized CycloneDX SBOMs across all 6 product repos (CR-026 / CR-035 / CR-042)
./scripts/sanitize_sbom.sh --dry-run
./scripts/sanitize_sbom.sh --all-repos

# 8. Inspect registered FastMCP stdio servers via Antigravity CLI (agy v1.5.13)
agy mcp list
```
