# Regulatory AI Compliance Pack (`v1.0.0` + `telemetry-ops` `v0.1.0` Scope)

Formal engineering-readiness compliance mapping dossier (`CR-033` / [`FEAT-007`](DEFECTS_AND_CAPA.md)) mapping the deterministic neuro-symbolic controls of the **`spanskikh`** cluster—the frozen `v1.0.0` 6-repository baseline (`spanskikh`, `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`) plus the 6th public product repository `spanskikh/telemetry-ops` (`v0.1.0`, `CR-042` / [`FEAT-016`](DEFECTS_AND_CAPA.md); `7` cluster repositories total, `23` disjoint `FastMCP` `stdio` tools = `19` `v1.0.0` baseline + `4` `telemetry_*` tools)—against **EU AI Act (Regulation (EU) 2024/1689 — Articles 9, 12, 14, 15)** and **ISO/IEC 42001:2023 (AI Management System — Clauses 4–10 & Annex A)**, backed by tamper-evident **SHA-256 Integrity-Hashed** Release Evidence Bundles (`python -m sandbox_init.compliance_pack --verify-bundle`, `CR-034` / [`FEAT-008`](DEFECTS_AND_CAPA.md), `CR-035` / [`FEAT-013`](DEFECTS_AND_CAPA.md), `CR-042` / [`FEAT-016`](DEFECTS_AND_CAPA.md); `6/6` product SBOMs + `4` cluster gates = `10` verified artifacts; external GPG/Sigstore signing is an optional manual human release step).

> **Non-Certification & Scope Disclaimer:** This dossier provides **engineering readiness evidence and verifiable control traceability**; it is **not legal advice, a conformity assessment, or CE/ISO certification**. Formal legal qualification, notified-body conformity assessment, and runtime operational governance remain the responsibility of the deploying operator.

---

## 1. Explicit Non-Claims & System Scope Boundaries

To uphold strict engineering honesty (`CAPA-014`, `CAPA-016`), this compliance pack explicitly declares what the cluster **does** and **does not** prove:

1. **Symbolic-Boundary Verification vs. Neural Weight Proofs:** All formal proofs (`Z3` SMT `assert_and_track` + iterative `unsat_core()`, `Pydantic v2` schema validators, `PostgreSQL btree_gist` `23P01` exclusion constraints) operate on the **deterministic symbolic, structural, and relational boundaries** around an untrusted LLM proposer. This repository does **not** perform neural-network weight or embedding perturbation proofs (no `ISO/IEC 24029` neural-network robustness claims).
2. **Offline CI Harnesses vs. Live Inference & Physical Hardware Benchmarks:** Offline verification suites use `httpx.MockTransport`, `InMemoryHybridEngine`, and simulated cold-chain sorter fault profiles (`telemetry-ops`, zero real warehouse PII or proprietary PLC vendor data) together with real `Z3` solvers and embedded `DuckDB` to prove verifier soundness, bitemporal consistency, concurrency safety, and chaos/loop determinism. Live local `Ollama` (`qwen2.5-coder:7b`, `nomic-embed-text`), `PostgreSQL` (`pgvector`, `btree_gist`), and localhost `Eclipse Mosquitto 2.0` (`127.0.0.1:18883`) -> `gRPC` behaviors are verified separately via `@pytest.mark.integration` (offline CI does not claim physical PLC actuator timing certification).
3. **SDLC Governance (`CAPA-008`) vs. Runtime Human Oversight:** The `CAPA-008` Human-in-the-Loop (HITL) Git gate restricts coding agents during software delivery (`git commit`, `git tag`, `git push` are human-only). It is an **SDLC governance control**, not runtime operational oversight of deployed AI business decisions (see Section 4).
4. **Local Runtime Execution vs. Cloud SDLC Tooling & GDPR/BDSG Scope:** All **runtime** product execution (`Ollama`, `Z3`, `DuckDB`, `PostgreSQL`) runs 100% locally with zero paid cloud LLM API keys. During software development and `CAPA-014` black-box audits, however, the developer/auditor invokes the external cloud-backed Antigravity CLI (`agy`) over OAuth on repository source and audit bundles. Full **GDPR/BDSG** operational workflows (DPIA, data retention schedules, DSAR/erasure, lawful-basis records) are **outside library scope** and remain deploying-operator duties.
5. **SHA-256 Integrity Hashing vs. Asymmetric Cryptographic Signatures:** `sandbox_init.compliance_pack` produces **SHA-256 Integrity-Hashed** canonical JSON manifests (`sha256` per artifact + `manifest_sha256`) for deterministic tamper-detection. It does **not** perform automated asymmetric key signing; attaching detached GPG or Sigstore/Cosign signatures is an optional manual human release step under `CAPA-008`.

---

## 2. EU AI Act Control Mapping (Articles 9, 12, 14, 15)

| EU AI Act Clause | Regulatory Objective | Implemented Cluster Engineering Controls | Verifiable Code / Doc Evidence | Bundle Artifact Kind (`sandbox_init.compliance_pack`) |
| :--- | :--- | :--- | :--- | :--- |
| **EU AI Act Article 9** *(Risk Management System)* | Continuous risk identification, defect tracking, adversarial testing, and residual-risk mitigation across lifecycle | Closed-loop defect/CAPA/feature registry (`BUG-001..015`, `CAPA-001..019`, `FEAT-001..016`); `Architect Clarify-Gate` & `ESC-01..ESC-05` escalation protocol (`CAPA-019`); mandatory **Two-Phase Black-Box Audit Gate** (`CAPA-014` / `CAPA-017` / `CAPA-018` under `sudo -u auditor -H`); deterministic 35-case adversarial payload regression gate across 7 families (`CR-030`, `CR-035`, `CR-042`, `PyRIT` taxonomy, `0` false `SAT` escapes); `Hypothesis` property & chaos fuzzing (`180+` policy specs, `200+` topologies, warehouse/customs/320-PUDO routing graphs, and `telemetry-ops` seeded cold-chain sorter fault profiles). | [`docs/DEFECTS_AND_CAPA.md`](DEFECTS_AND_CAPA.md), [`DEVPROCESS.md`](../DEVPROCESS.md), `sandbox-init/src/sandbox_init/redteam.py`, `sandbox-init/src/sandbox_init/release_audit.py`, `abstract-ops/tests/test_adversarial_cegis.py`, `logistics-ops/tests/test_warehouse.py`, `telemetry-ops/tests/test_chaos_properties.py` | `redteam_gate`, `release_audit` |
| **EU AI Act Article 12** *(Record-Keeping & Automatic Logging)* | Traceable event logging over operation and lifecycle to enable post-hoc auditing and replay | W3C TraceContext / `OpenInference` `trace_id`, `span_id`, and `parent_span_id` propagation across all 6 `FastMCP` `stdio` hops (`CR-029`, `CR-035`, `CR-042`); thread-safe `DuckDB` audit tables (`orchestration_traces`, `redteam_audits`, `business_uat_runs`, `event_audit_log` including rejected check-in attempts, `DuckDBAuditStore` monotonic logistics traces, `telemetry-ops` bitemporal `(valid_time, transaction_time)` interval ledger with `batch_id` idempotency, policy/IR logs, `BUG-009`); offline Golden Trace replay (`7/7` scenarios, `mismatches=0`); PID-scoped `scripts/run_logged.sh` logs & `CAPA-009` phase logs; Git-tracked `docs/dev-log/` and `docs/releases/*`. | `sandbox-init/src/sandbox_init/trace.py`, `sandbox-init/src/sandbox_init/store.py`, `sandbox-init/src/sandbox_init/orchestrator.py`, `sandbox-init/src/sandbox_init/business_uat.py`, `hostel-ops/src/hostel_ops/server.py`, `logistics-ops/src/logistics_ops/store.py`, `telemetry-ops/src/telemetry_ops/bitemporal_graph.py`, [`scripts/run_logged.sh`](../scripts/run_logged.sh) | `golden_trace`, `business_uat`, `release_audit` |
| **EU AI Act Article 14** *(Human Oversight)* | Prevent automation bias, enable human intervention, and define clear human-control boundaries | **SDLC Layer (`CAPA-008`, `CAPA-019`):** Mandatory two-phase `--mode plan` -> `--mode accept-edits` execution, `ESC-01..ESC-05` `ESCALATION_BRIEF.md` stop-triggers, and strict HITL Git perimeter (`git commit`/`tag`/`push` strictly human-only). **Runtime Fail-Closed Layer:** Verifiers never auto-commit on `UNSAT` or non-converged CEGIS (`proposal=None` in `interview-ops` `BUG-012`, optimistic SQL `WHERE clean_state = 'CLEAN'` in `hostel-ops` `BUG-006`, fail-closed `ESCALATED_MANUAL` / `HOLD_DISCREPANCY` / `HOLD_CUSTOMS` in `logistics-ops`, fail-closed `EMERGENCY_HALT` > `QUARANTINE_DIVERT` > `BYPASS_HOLDING_LOOP` precedence in `telemetry-ops`, explicit `missing_required_skills` disclosure, `UAT-1..UAT-7` stakeholder checks). | [`DEVPROCESS.md`](../DEVPROCESS.md), [`GEMINI.md`](../GEMINI.md), [`docs/PRODUCT_GUIDE.md`](PRODUCT_GUIDE.md), `sandbox-init/src/sandbox_init/business_uat.py`, `hostel-ops/src/hostel_ops/server.py`, `interview-ops/src/interview_ops/server.py`, `logistics-ops/src/logistics_ops/fsm.py`, `telemetry-ops/src/telemetry_ops/verifier.py` | `business_uat`, `release_audit` |
| **EU AI Act Article 15** *(Accuracy, Robustness & Cybersecurity)* | Deterministic accuracy bounds, fail-closed robustness against manipulation, and supply-chain security | `Z3` SMT proofs with real iterative `unsat_core()` (`sandbox-init`, `abstract-ops` priority effective activation `BUG-008`, `interview-ops` hyphen-safe lexical guard `BUG-007`/`BUG-012`, `hostel-ops` cross-bed binding & zero-sum ledger `BUG-010`/`BUG-011`, `logistics-ops` exact `Decimal`/`z3.RealVal` + `label_vars` slotting/customs/320-PUDO routing, `telemetry-ops` explicit-presence `Protobuf Edition 2023` + `250 ms` Z3 `INV-01..04` cold-chain/interlock proofs); `PostgreSQL btree_gist` `23P01` concurrency backstop (`BUG-001`); live `pgvector` RRF benchmark (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 75.41 ms`); `CycloneDX` SBOM PEP 610 `file://` sanitization (`CAPA-007`, `6/6` product repos); non-root Docker (`CAPA-015`); SHA-256 tamper-evident bundle digests (`CR-034`). | `sandbox-init/src/sandbox_init/verifier.py`, `sandbox-init/src/sandbox_init/sbom.py`, `sandbox-init/src/sandbox_init/compliance_pack.py`, `abstract-ops/src/abstract_ops/verifier.py`, `interview-ops/src/interview_ops/verifier.py`, `hostel-ops/src/hostel_ops/verifier.py`, `logistics-ops/src/logistics_ops/{warehouse,customs,routing,mcp_server}.py`, `telemetry-ops/src/telemetry_ops/{verifier,mcp_server}.py` | `sbom`, `golden_trace`, `redteam_gate` |

---

## 3. ISO/IEC 42001:2023 (AI Management System) Alignment Matrix

| ISO/IEC 42001 Clause / Annex | Management System Requirement | Implemented Cluster Control & Traceable Artifact |
| :--- | :--- | :--- |
| **Clause 4 (Context of the Organization)** | Scope definition, stakeholder boundaries, and applicability limits | [`README.md`](../README.md), [`docs/ARCHITECTURE.md`](ARCHITECTURE.md), [`docs/PRODUCT_GUIDE.md`](PRODUCT_GUIDE.md), and Section 1 & Section 4 of this dossier (explicit standalone vs. cluster scope and non-claims). |
| **Clause 5 (Leadership & Policy)** | Normative governance policy, role boundaries, and authority assignment | Frozen [`DEVPROCESS.md`](../DEVPROCESS.md) (`v1.0.0` baseline) and [`GEMINI.md`](../GEMINI.md) workspace anchor (`CAPA-008` HITL Git perimeter and SSoT anti-duplication `CAPA-004`/`CAPA-005`). |
| **Clause 6 (Planning & Risk Assessment)** | Backlog-driven change planning, risk criteria, and formal DoD | Unified `FEAT-001..016` intake in [`docs/DEFECTS_AND_CAPA.md`](DEFECTS_AND_CAPA.md) (`CAPA-012`), `Architect Clarify-Gate` (`CAPA-019`), per-release `docs/releases/vX.Y.Z-refine.md` specifications, and [`RELEASES.md`](../RELEASES.md). |
| **Clause 7 (Support & Documented Information)** | Controlled documentation, version synchronization, and reproducible build environments | `CAPA-011` `pyproject.toml` version parity across the `v1.0.0` 6-repo cluster (`1.0.0`) and `telemetry-ops` (`0.1.0`, standalone `release_audit --target-version 0.1.0 --check-sdlc --check-goals` passed), `CAPA-015` PEP 517 `[build-system]` + active `.github/workflows/ci.yml` + non-root Docker, `CAPA-016` / `CAPA-018` profile/guide & 7-pillar goal-traceability sync, and `test_profile_quality.py` validators. |
| **Clause 8 (Operation & Lifecycle Controls)** | Operational verification gates, protocol contracts, and supply-chain hygiene | `23`-tool disjoint `FastMCP` `stdio` contract suites across `6` product servers (`19` `v1.0.0` baseline + `4` `telemetry_*` tools in `telemetry-ops`), `Z3` / `CEGIS` / `PostgreSQL` / `DuckDB` relational & bitemporal verification gates, `CycloneDX` SBOM sanitization (`CAPA-007`, `6/6` product repos), and `sandbox_init.compliance_pack` SHA-256 evidence bundles. |
| **Clause 9 (Performance Evaluation & Internal Audit)** | Empirical evaluation, meta-testing, and independent internal audits | `UAT-1..UAT-7` Business UAT (`CR-031`, `CR-035`, `CR-042`), `35/35` adversarial payload gate across `7` families (`CR-030`, `CR-035`, `CR-042`), `telemetry-ops` `35` offline + `1` live `Mosquitto 2.0`/gRPC CI verification (`49130037953`), `42` hub seeded mutation counterexamples (`tests/test_profile_quality.py`), and `CAPA-014` / `CAPA-017` / `CAPA-018` OS-isolated zero-context black-box audits (`scripts/run_isolated_audit.sh`). |
| **Clause 10 (Improvement & Corrective Action)** | Nonconformity logging, root-cause analysis, and systemic preventive actions | Closed-loop `BUG-001..015` -> `CAPA-001..019` corrective/preventive registry in [`docs/DEFECTS_AND_CAPA.md`](DEFECTS_AND_CAPA.md) and post-release retrospectives (`docs/releases/v*-retrospective.md`). |
| **Annex A (AI Controls — Data, Verification, Transparency, Third-Party)** | Verification tooling, provenance, logging, and third-party dependency controls | `A.6` (AI lifecycle verification via `Z3`, `CEGIS`, Golden Replay, `telemetry-ops` seeded chaos), `A.7` (SSOT grounding in `interview-ops`, zero-sum ledger in `hostel-ops`, HS/TARIC & warehouse/routing invariants in `logistics-ops`, bitemporal cold-chain ledger in `telemetry-ops`), `A.8` (honest mock-vs-live and SDLC disclosure), `A.10` (`CycloneDX` SBOM sanitization & local-first runtime). |

---

## 4. SDLC vs. Runtime Operator Responsibility Matrix

| Control Area | Provided by `spanskikh` Cluster (SDLC & Library Layer) | Required from Deploying Organization (Runtime Operator Layer) |
| :--- | :--- | :--- |
| **Human Oversight (EU AI Act Art. 14)** | Enforces `CAPA-008` HITL Git perimeter during SDLC; fails closed (`UNSAT` / `proposal=None` / `ESCALATED_MANUAL`) and surfaces minimal `Z3` `unsat_core()` + `missing_required_skills` for review. | Configure operational approval queues, escalation SLAs, kill-switches, and trained human reviewers for high-stakes business decisions before acting on `SAT` outputs. |
| **Logging & Retention (EU AI Act Art. 12)** | Emits W3C `trace_id` spans and persists structured audit records to thread-safe `DuckDB` and `PostgreSQL`, plus SHA-256 release evidence manifests. | Configure immutable WORM/SIEM archival, log retention windows, access controls, and backup/recovery policies in production environments. |
| **Data Protection & GDPR/BDSG** | Keeps runtime inference (`Ollama`) and databases local with zero paid cloud API egress; rejects hardcoded secrets and workstation paths in Git artifacts. | Execute DPIA, lawful-basis records, PII minimization/pseudonymization, DSAR erasure workflows, and vendor DPA review if cloud tools are used in SDLC. |
| **Model & Infrastructure Operations (Art. 15)** | Verifies symbolic/schema/SQL invariants, static adversarial payloads (`35/35`), and Python dependency SBOMs (`CycloneDX`, `6/6` product repos). | Manage OS/container CVE patching, host TLS/mTLS, secret vaults, live model drift monitoring, and production capacity alerting. |

---

## 5. Automated Evidence Generation & Verification Commands (`CR-034`, `CR-035`)

Operators and auditors verify both this compliance dossier and the tamper-evident SHA-256 Release Evidence Bundle offline via `sandbox-init`:

```bash
cd ~/projects/sandbox-init

# 1. Verify compliance dossier clause coverage (EU AI Act Art. 9/12/14/15 + ISO/IEC 42001)
PYTHONPATH=src .venv/bin/python -m sandbox_init.compliance_pack \
  --check-matrix --projects-root ~/projects --format summary

# 2. Run version-aware SDLC, compliance dossier & 7-pillar goal audit across all 7 repos (1.0.0 cohort + telemetry-ops 0.1.0)
PYTHONPATH=src .venv/bin/python -m sandbox_init.release_audit \
  --all-repos --projects-root ~/projects --target-version 1.0.0 \
  --check-sdlc --require-symlinks --check-compliance-doc --check-goals --format summary

# 3. Generate and verify a tamper-evident SHA-256 Release Evidence Bundle (6 product SBOMs + all gates)
./scripts/run_compliance_pack.sh --dry-run
PYTHONPATH=src .venv/bin/python -m sandbox_init.compliance_pack \
  --generate-bundle --projects-root ~/projects --target-version 1.0.0 \
  --output ~/projects/tmp/v1.0.0-evidence-bundle.json --format summary
PYTHONPATH=src .venv/bin/python -m sandbox_init.compliance_pack \
  --verify-bundle ~/projects/tmp/v1.0.0-evidence-bundle.json --format summary
```

---

## 6. Known Technical Boundaries & Post-`v1.0.0` Architectural Roadmap (`CR-036..CR-040` & Hop-6 Onboarding)

Phase B black-box verification re-audits confirmed all `v1.0.0` release invariants while identifying five intentional `v1.0.0` scope boundaries (`CR-036..CR-040`) plus the follow-up Hop-6 cluster onboarding milestone for `telemetry-ops` (`v0.1.0`, PUBLIC):

| Planned Milestone | Target Repos | Known Technical Boundary | Planned Architectural Enhancement |
| :--- | :--- | :--- | :--- |
| **`CR-036`** | `abstract-ops`, `interview-ops` | Policy fields (`clearance_level`, `is_external`, `amount`, `mfa_verified`) and canonical tech skill lexicons are statically compiled per domain. | Configurable operator-supplied domain schemas and externalized skill lexicons validated at startup. |
| **`CR-037`** | `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops` | Budget caps (`hippo=24 GiB`, `rhino=16 GiB`) and MCP tool parameters rely on trusted-caller defaults outside explicit CEGIS `max_iters` guards. | Explicit trusted-caller budget bounds, per-tool input ceilings, and configurable capacity profiles. |
| **`CR-038`** | `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `sandbox-init` | W3C `trace_id` is persisted in `sandbox-init` `orchestration_traces`, while product-local audit tables do not yet store `trace_id` and serialized `unsat_cores_json` uniformly. | Persist `trace_id` and `unsat_cores_json` columns across all product `DuckDB` and `PostgreSQL` audit tables. |
| **`CR-039`** | `interview-ops`, `hostel-ops`, `logistics-ops` | SSOT candidate records, bed/booking fixtures, and HS/PUDO reference catalogs are seeded via CLI/store methods rather than dedicated authenticated MCP ingestion tools. | Add authenticated `FastMCP` ingestion tools with schema + Z3 pre-commit validation for SSOT, bed-state, and catalog onboarding. |
| **`CR-040`** | `abstract-ops`, `sandbox-init` | Policy conditions evaluate single-variable comparisons (`field op literal`) and fixed two-node RAM inequalities. | Extend SMT compilers to relational multi-variable Z3 constraints (e.g., cross-field policy expressions and N-node affinity placement). |
| **`CR-042` Hop-6 Onboarding (Completed)** | `sandbox-init`, `telemetry-ops`, `spanskikh` | `telemetry-ops` (`v0.1.0`, PUBLIC) remains on its `v0.1.0` cohort while the `v1.0.0` cluster stays frozen. | Completed: onboarded `telemetry-ops` as Hop 6 in `sandbox_init.orchestrator` (`23` tools, `7` Golden Traces), added Family 7 (`35/35` red-team), `UAT-7`, version-aware `7`-repo `release_audit.py` (`1.0.0` cohort + `telemetry-ops` `0.1.0`), `6/6` SBOM `compliance_pack.py`, and hub `CLUSTER_REPOS`. |
