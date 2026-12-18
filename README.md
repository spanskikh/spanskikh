# `spanskikh/spanskikh` — Neuro-Symbolic Verification Cluster (Governance & SSoT Hub)

[![Hub CI](https://github.com/spanskikh/spanskikh/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/spanskikh/actions/workflows/ci.yml)

## What This Repository Is & Who Uses It

**`spanskikh/spanskikh` (`v1.5.0`)** is the **documentation, architecture, regulatory compliance, and governance Single Source of Truth (SSoT) hub** (anchored by machine-readable [`cluster_manifest.json`](cluster_manifest.json)) for six standalone, local-first neuro-symbolic verification tools (`7` cluster repositories total: `spanskikh/sandbox-init` at `v1.6.0`, `spanskikh/interview-ops` and `spanskikh/hostel-ops` at `v1.2.0`, `spanskikh/abstract-ops` at `v2.2.0`, `spanskikh/logistics-ops` at `v2.2.0`, plus `spanskikh/telemetry-ops` at `v0.3.0` PUBLIC). This repository contains **no product `src/` source code**—it houses the frozen `v1.0.0` engineering standard (`DEVPROCESS.md`), machine-readable `cluster_manifest.json`, architecture/product/compliance dossiers (`docs/ARCHITECTURE.md`, `docs/PRODUCT_GUIDE.md`, `docs/COMPLIANCE_PACK.md`), defect/CAPA/backlog registry, audit/logging shell tooling (`scripts/`), and hub verification tests (`tests/`).

The six product repositories indexed below solve a concrete operational problem for platform engineers, security/compliance teams, technical recruiters, hospitality/ledger operators, supply-chain directors, and industrial AIoT automation leads: **stopping untrusted LLM proposals and noisy edge telemetry from causing out-of-memory crashes, access-policy backdoors, fabricated resume/RFP claims, double-booked rooms/unbalanced ledgers, unsafe warehouse slotting, non-compliant customs filings, invalid multi-carrier routes, or undetected cold-chain thermal spoilage and diverter gate collisions.** Each tool validates every proposal or telemetry frame deterministically with `Pydantic v2` / `Protobuf Edition 2023`, the `Z3` SMT solver, and relational/bitemporal database constraints—running locally with zero paid cloud LLM API keys at runtime.

---

## Concrete `Input -> Action -> Output` Workflows

| Repository | Concrete Input | Action (CLI / MCP Tool) | Deterministic Output |
| :--- | :--- | :--- | :--- |
| **`spanskikh`** *(this hub)* | Markdown docs, `CHANGELOG.md`, `BACKLOG.md`, CI workflows, shell scripts | `.venv/bin/pytest -v` (pure validators + seeded mutation tests + script tests) | `0` violations (catches Cyrillic leaks, host paths, DSN secrets, duplicate IDs/headers, broken links/anchors, CI drift, script regressions) |
| **[`sandbox-init`](https://github.com/spanskikh/sandbox-init)** | Node RAM plan JSON: `{"hippo": {"llm_ram_gb": 12, "db_ram_gb": 4, "reserve_gb": 4}, "rhino": {"llm_ram_gb": 7, "db_ram_gb": 5, "reserve_gb": 3}}` | Single-repo `check_cluster_plan` (`FastMCP` `stdio` or `sandbox_init.verifier` / `.venv/bin/pytest -v -m "not integration"`); multi-repo 6-hop chain via `sandbox_init.orchestrator --scenario all` (28 disjoint tools; offline fallback shims when siblings absent) | `UNSAT` (`rhino anti-affinity violation: r_llm > 6 requires r_db <= 4`) or `SAT` with verified slack GiB per node |
| **[`abstract-ops`](https://github.com/spanskikh/abstract-ops)** | Prioritized RBAC/underwriting ruleset JSON allowing `is_external=true, mfa_verified=false`, or CycloneDX `1.6+` CBOM JSON with `RSA-2048` / `X25519MLKEM768` + `ML-DSA-65` | `audit_policy_ruleset` / `abstract_verify_cbom_pqc_readiness` / `python -m abstract_ops.cegis --offline-demo` | `UNSAT` with `unsat_core` + exact counterexample (`PQC-INV-01..05` or RBAC MFA/shadowing), or `SAT` with verified agility & DuckDB readiness matrix |
| **[`interview-ops`](https://github.com/spanskikh/interview-ops)** | Candidate SSOT experience JSON (`skills=["Python","Z3"]`, `2023..2024`) + tailored bullet claiming `"Kubernetes-based pipelines (2019-2024)"` | `audit_cv_proposal` / `python -m interview_ops.cegis --offline-demo` | `UNSAT` blocking unverified skill `"Kubernetes"` and forged year `2019`, or `SAT` with verified claims + honest `missing_required_skills` |
| **[`hostel-ops`](https://github.com/spanskikh/hostel-ops)** | Check-in JSON (`bed_id="BED-A1"`, days `[15, 18)`, split legs `+6000, +6000, -12000` cents) + authoritative DB `clean_state` | `audit_hostel_checkin` / `python -m hostel_ops.cegis --offline` | `SAT` (`sum == 0`, disjoint stay, `CLEAN` bed, `bed_id` bound) or `UNSAT` with iterative `Z3` `unsat_core` symbols (`23P01` backstop on live Postgres) |
| **[`logistics-ops`](https://github.com/spanskikh/logistics-ops)** | 3-node order payload: ASN/bin slotting, HS/TARIC customs textile fiber (`60% cotton, 20% wool`), and 320-PUDO COD route request | `verify_slotting` / `classify_customs` / `plan_delivery_route` / `python -m logistics_ops.mcp_server --offline-demo` | `SAT` optimal route (`LINEHAUL_IN_TRANSIT`, `PUDO-BER-001`) or fail-closed `UNSAT` (`HOLD_CUSTOMS`, `unsat_core: ["TEXTILE_COMPOSITION_NOT_100:CUS-BAD-01"]`) logged to `DuckDB` |
| **[`telemetry-ops`](https://github.com/spanskikh/telemetry-ops)** | Binary `Protobuf Edition 2023` `CellTelemetryEnvelope` (`TelemetryFrame`, `ToteEvent`, `GraphPatchBatch`, `ActuatorAck`, W3C `traceparent`) over `MQTT`/`gRPC` or gate-occupancy/cell snapshot | `telemetry_verify_cell_state` / `telemetry_verify_gate_occupancy` / `telemetry_query_bitemporal_state` / `telemetry_run_chaos_simulation` / `uv run pytest -v -m "not integration"` | Fail-closed `ActuatorCommand` (`ROUTE_NORMAL`, `QUARANTINE_DIVERT`, `BYPASS_HOLDING_LOOP`, or `EMERGENCY_HALT`) with minimal `Z3` `unsat_core` (`INV-01..05`, `250 ms` timeout), `ActuatorFsm` latch, and `DuckDB` bitemporal Parquet/JSONL audit exports |

---

## Goal-Traceability Matrix

| Explicit Business & Technical Goals | Implicit Constraints & Non-Claims | Success Criteria (Exit Gates) | Risks & Mitigations | Tests & Metrics |
| :--- | :--- | :--- | :--- | :--- |
| **Eliminate silent AI, PQC & AIoT operational failures** (OOM outages, RBAC/MFA backdoors, post-quantum crypto downgrades/CBOM spoofing, fabricated CV/RFP claims, double-booked rooms/unbalanced ledgers, unsafe warehouse slotting/customs/routing dispatches, and cold-chain thermal spoilage, overlapping gate occupancy, or stalled diverter actuator ACKs) for platform, security, recruiting, hospitality, supply-chain, and warehouse-automation teams via deterministic `Z3` SMT proofs (`INV-01..05`, `PQC-INV-01..05`), `ActuatorFsm`, `Pydantic v2`, `Protobuf Edition 2023`, `PostgreSQL btree_gist`, `DuckDB` bitemporal/CBOM ledgers, and frozen SDLC governance. | **100% local-first runtime (zero paid cloud LLM APIs or SaaS brokers);** bounded `hippo` `24 GiB` / `rhino` `16 GiB` reference envelope; localhost-only `Mosquitto 2.0` (`127.0.0.1:18883`); non-root `python:3.12-slim` containers. **Non-Claims:** offline `MockTransport` and simulated cold-chain cell chaos harnesses verify solver/contract soundness (not live LLM accuracy or physical PLC timing); [`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md) delivers engineering readiness evidence (not legal certification) and separates SDLC `agy` usage from deploying-operator GDPR duties; no neural weight proofs (`ISO/IEC 24029`). | `0` false `SAT` escapes (`50/50` adversarial payloads across `10` families, `180` policy + `60` Hypothesis CBOM specs, `0.0%` double-booking, `0.0%` logistics slotting/customs/routing and `telemetry-ops` Z3/FSM/chaos false `SAT`); `Recall@3 >= 0.90`, `MRR >= 0.85`, `p95 < 150 ms`; `< 500 ms` p95 320-PUDO routing; `< 250 ms` Z3 cell timeout; `0` `ruff`/`mypy --strict`/release-audit violations across all `7` cluster repos (`1.0.0` cohort + `abstract-ops` `2.0.0` + `telemetry-ops` `0.2.0`, `--check-sdlc --check-goals`); `42/42` hub seeded mutations; `0` SHA-256 bundle mismatches (`6/6` SBOMs + `4` gates). | **OOM / policy & PQC bypass / hallucination / TOCTOU / logistics & cold-chain actuator faults** -> Z3 `unsat_core()` (`INV-01..05`, `PQC-INV-01..05`) + `ActuatorFsm` `TIMEOUT_HALT` latch + `btree_gist` (`23P01`) + 14-state DAG FSM + bitemporal/CBOM `DuckDB` stores + Parquet/JSONL SHA-256 audit exports + fail-closed `EMERGENCY_HALT`/`QUARANTINE_DIVERT`; **Doc/registry/SBOM drift** -> pure-function validators + PEP 610 sanitizer + two-phase OS-isolated black-box audits (`sudo -u auditor -H`); **Evidence tampering** -> canonical SHA-256 Release Evidence Bundle. | `900` offline product tests (`177` `sandbox-init` `v1.6.0`, `82` `abstract-ops` `v2.2.0`, `68` `interview-ops` `v1.2.0`, `65` `hostel-ops` `v1.2.0`, `461` `logistics-ops` `v2.2.0`, `47` `telemetry-ops` `v0.3.0`; upgraded from `846` initial manifest baseline to `1011` in `cluster_manifest.json`) + `111` hub governance/script/mutation checks (`42` seeded mutations) = `1011` total offline + `8/8` live `@pytest.mark.integration` tests (`v0.10.2`) + `2/2` live `Mosquitto 2.0`/gRPC integration tests (`telemetry-ops` `v0.2.0`) + `1/1` live Hop-6 integration test (`sandbox-init`), `0` `ruff`/`mypy --strict` errors. |

## External Demo Scenarios

### Demo Track A: Business / Hiring Manager

**Goal (2–3 minutes, zero paid API keys or external cloud accounts):** Verify that this engineering portfolio stops expensive AI failure modes deterministically, proves compliance readiness honestly, and tests its own governance gates against seeded defects.

1. **What fails without deterministic verification:** Probabilistic LLM outputs and noisy edge telemetry can over-allocate server RAM, silently disable MFA in access policies, fabricate resume credentials, post double-booked rooms and unbalanced cash ledgers, dispatch non-compliant customs filings and unsafe warehouse bin assignments, or miss cumulative cold-chain spoilage and fire conflicting sorter diverter gates—without raising syntax errors.
2. **Run one hub self-audit:** Clone this hub repository and run `.venv/bin/pytest -v` (`111` checks, `< 5` seconds) to confirm the governance suite verifies the canonical cluster manifest and catches `42` seeded defect counterexamples (broken links, count drift, legal overclaims, leaked secrets, and missing goal/demo coverage).
3. **Run any standalone product demo offline:** Execute `docker compose run --rm auditor` in `abstract-ops` (blocks an unsafe MFA bypass and repairs it into a proven safe policy in 2 iterations), `docker compose run --rm rag-qa` in `interview-ops` (blocks a hallucinated Kubernetes claim and reports an honest skill gap), `docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline` in `hostel-ops` (blocks dirty-room and unbalanced ledger check-ins), `docker compose run --rm logistics python -m logistics_ops.mcp_server --offline-demo` in `logistics-ops` (routes a valid cross-border COD shipment while halting an incomplete 80% textile customs declaration), or `uv run pytest -v tests/test_z3_invariants.py tests/test_chaos_properties.py` in `telemetry-ops` (diverts a chilled tote after cumulative thermal excursion and halts unsafe diverter interlocks)—demonstrating immediate, auditable risk reduction at zero runtime API cost.

### Demo Track B: Technical / Systems Architect

Reproduce the full cross-repository governance audit, the 6-hop `FastMCP` `stdio` neuro-symbolic orchestration showcase (`28` disjoint tools across `6` product servers), the 50-case adversarial regression gate (`10` families), the 8-scenario Business UAT suite (`UAT-1..UAT-8`), version-aware `7`-repo release audit (`1.0.0` cohort + `abstract-ops` `2.0.0` + `logistics-ops` `2.0.0` + `telemetry-ops` `0.2.0`, `--check-manifest`), and SHA-256 Release Evidence Bundle verification locally:

```bash
# 1. Verify this governance hub (lint, strict typing, 42 seeded mutations, manifest & script tests)
.venv/bin/ruff check tests docs/dev-log
.venv/bin/mypy --strict tests docs/dev-log
.venv/bin/pytest -v

# 2. From sibling sandbox-init, run 6-hop FastMCP orchestration (28 tools) + 50-case adversarial + UAT-1..8
cd ../sandbox-init
PYTHONPATH=src .venv/bin/python -m sandbox_init.orchestrator --scenario all --format summary
./scripts/run_redteam_gate.sh --format summary
./scripts/run_business_uat.sh --scenario all --format summary

# 3. Enforce frozen SDLC, EU AI Act/ISO 42001 dossier, 7-pillar goal traceability & manifest parity across all 7 repos
PYTHONPATH=src .venv/bin/python -m sandbox_init.release_audit \
  --all-repos --projects-root .. --target-version 1.0.0 \
  --check-sdlc --require-symlinks --check-compliance-doc --check-goals --check-manifest --format summary

# 4. Verify 6th product telemetry-ops standalone (v0.2.0, PUBLIC, 44 offline + 2 live Mosquitto/gRPC tests)
cd ../telemetry-ops
uv sync --locked && uv run ruff check . && uv run mypy --strict src tests
uv run pytest -v -m "not integration"

# 5. Generate and verify canonical SHA-256 Release Evidence Bundle (6 product SBOMs + all 4 cluster gates)
cd ../sandbox-init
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

## Governance, Architecture & Product Navigation (`v1.0.0` + `abstract-ops` & `logistics-ops` `v2.0.0` + `telemetry-ops` `v0.2.0`)

- **Cluster Architecture & Verification Stack:** [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — Standalone offline vs. two-node cluster topology, `28`-tool `FastMCP` `stdio` namespace contract across `6` product servers (`cluster_manifest.json` SSoT: `sandbox-init` `4` + `abstract-ops` `3` + `interview-ops` `3` + `hostel-ops` `3` + `logistics-ops` `10` + `telemetry-ops` `5`), `Z3` / `ActuatorFsm` / `PostgreSQL` / `DuckDB` / `Protobuf Edition 2023` oracle stack, and active `v1.0.0` standards alignment.
- **Regulatory AI Compliance Pack (`CR-033` / `CR-034`):** [`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md) — EU AI Act (Art. 9, 12, 14, 15) & ISO/IEC 42001 control matrix, SDLC vs. runtime operator responsibility boundaries, explicit non-claims, and tamper-evident SHA-256 Release Evidence Bundle CLI (`python -m sandbox_init.compliance_pack`).
- **Business Product & Operator Guide:** [`docs/PRODUCT_GUIDE.md`](docs/PRODUCT_GUIDE.md) — Stakeholder workflows (`UAT-1..UAT-8` including Section 3.2 `abstract-ops v2.0.0` PQC CBOM, Section 3.5 `logistics-ops v2.0.0` multi-domain verification, & Section 3.6 `telemetry-ops`), prevented operational risks, prerequisite tables, and copy-pasteable offline + cluster quickstarts.
- **SDLC, Defect/CAPA & Release SSoT:** [`cluster_manifest.json`](cluster_manifest.json) · [`DEVPROCESS.md`](DEVPROCESS.md) · [`RELEASES.md`](RELEASES.md) · [`CHANGELOG.md`](CHANGELOG.md) · [`docs/BACKLOG.md`](docs/BACKLOG.md) (`BUG-001..015`, `CAPA-001..020`, `FEAT-001..020`) · [`docs/releases/v0.10.2-retrospective.md`](docs/releases/v0.10.2-retrospective.md)

### Synthetic Multi-MCP Orchestration Showcase (`6`-Hop Showcase, `28` Tools)

The six products serve **separate operational domains** and run standalone. The diagram below illustrates the **synthetic 6-hop multi-MCP orchestration showcase** (`28` disjoint tools across `6` product servers) implemented in `sandbox-init` (`sandbox_init.orchestrator`) to exercise cross-repository `FastMCP` `stdio` composition, namespace disjointness, fail-closed `UNSAT` short-circuiting, and W3C `trace_id` propagation across independent worker servers (`v1.0.0` cohort + **B1: `abstract-ops` `v2.0.0`** + **E1: `logistics-ops` `v2.0.0`** + **F1: `spanskikh/telemetry-ops` `v0.2.0`**):

```mermaid
flowchart TB
    SI["A1: spanskikh/sandbox-init (v1.5.0) — Z3 Capacity, Dynamic Planner, FastMCP Supervisor, Compliance Pack, SBOM/CBOM & MCP Parity"]
    AO["B1: spanskikh/abstract-ops (v2.1.0) — Z3 Priority Policy Auditor, CEGIS & PQC CBOM (PQC-INV-01..05)"]
    IO["C1: spanskikh/interview-ops (v1.1.0) — Hybrid RRF Retrieval & Z3 Anti-Hallucination Guard"]
    HO["D1: spanskikh/hostel-ops (v1.1.0) — PostgreSQL btree_gist (23P01), Clean-State & Z3 Ledger"]
    LO["E1: spanskikh/logistics-ops (v2.1.0) — Z3 Warehouse, Expedition, SCM, Customs & 320-PUDO Routing"]
    TO["F1: spanskikh/telemetry-ops (v0.2.0) — Protobuf Ed.2023, ActuatorFsm, Bitemporal Ledger & Z3 INV-01..05"]
    SI -->|"Hop 1 -> Hop 2 (TRACEPARENT)"| AO
    AO -->|"Hop 2 -> Hop 3 (SAT Gate)"| IO
    IO -->|"Hop 3 -> Hop 4 (SAT Gate)"| HO
    HO -->|"Hop 4 -> Hop 5 (SAT Gate)"| LO
    LO -->|"Hop 5 -> Hop 6 (SAT Gate)"| TO
```

---

## 6-Repository Product Portfolio Matrix (`7` Cluster Repos Total: `v1.0.0` Baseline + `abstract-ops` & `logistics-ops` `v2.0.0` + `telemetry-ops` `v0.2.0`)

All six product repositories (`v1.0.0` cohort + `abstract-ops` `v2.0.0` `CR-044`/`FEAT-018` + `logistics-ops` `v2.0.0` `CR-045`/`FEAT-019` + `telemetry-ops` `v0.2.0` `CR-042`/`CR-043`/`FEAT-016`/`FEAT-017`) ship PEP 517 packaging, active GitHub Actions CI, a standardized 5-section `docs/ENGINEERING_PROFILE.md`, hardened non-root `python:3.12-slim` Docker setups, and standalone offline verification (`FEAT-006..008`, `FEAT-011..020`; `BUG-001..015` and `CAPA-014..020` are `RESOLVED / VERIFIED` in [`docs/BACKLOG.md`](docs/BACKLOG.md)):

| Repo & Live CI | Release Tag | System Architecture Pattern | Deterministic Verification Oracle | Verified Offline Suite & Standalone Demo (`FEAT-011`) |
| :--- | :--- | :--- | :--- | :--- |
| **A1: [`spanskikh/sandbox-init`](https://github.com/spanskikh/sandbox-init)**<br>[Architecture](https://github.com/spanskikh/sandbox-init/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/sandbox-init/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/sandbox-init/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/sandbox-init/actions/workflows/ci.yml) | `v1.5.0` | 6-hop `FastMCP` `stdio` Supervisor/Worker showcase (`28` disjoint tools), W3C `trace_id` Golden Replay (`7` scenarios, `CR-029`, `CR-035`, `CR-042`, `CR-043`, `CR-044`, `CR-045`), 50-case deterministic adversarial payload runner across `10` families (`CR-030`, `CR-035`, `CR-042..CR-045`), Z3 dynamic risk-/failure-driven coverage planner (`CR-049`), manifest-backed SDLC, SemVer, full-regression & goal-traceability auditor (`--check-manifest --require-full-regression`, `CR-046`, `CR-049`), automated 6-surface version bump, 7-repo SBOM/CBOM PQC gate & live stdio MCP parity gate (`CR-051`), SHA-256 Release Evidence Bundle CLI (`6/6` SBOMs, `CR-034`), shared `CycloneDX` sanitizer (`CR-026`) | `Z3` multi-node RAM & anti-affinity SMT solver (`BUG-014`) + `Z3` `cluster_manifest.json` & Risk Register verifier (`CR-046`, `CR-049`) + `Z3` `QF_LIA` dynamic test planner + `Z3` SemVer/MCP-disjointness/PQC gates (`CR-051`), `200` `Hypothesis` topology & telemetry property cases, thread-safe `DuckDB` audit store (`BUG-009`), PEP 610 SBOM hygiene (`CAPA-007`), SHA-256 canonical bundle verification (`CR-034`) | `154` offline (`138` baseline floor in `cluster_manifest.json`) + `4` live integration tests (`0` `ruff`/`mypy --strict` errors), `50/50` adversarial blocks, `7/7` Golden Replays & `8/8` UATs (`UAT-1..UAT-8`).<br>Single-repo: `.venv/bin/pytest -v -m "not integration"` or `docker compose run --rm verifier pytest -v -m "not integration"` (6-repo `orchestrator --scenario all` supports offline fallback shims) |
| **B1: [`spanskikh/abstract-ops`](https://github.com/spanskikh/abstract-ops)**<br>[Architecture](https://github.com/spanskikh/abstract-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/abstract-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/abstract-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/abstract-ops/actions/workflows/ci.yml) | `v2.1.0` | RBAC & financial underwriting policy verifier + bounded `CEGIS` self-correction loop (`1 <= max_iters <= 20`, async `DuckDB` offloading, `BUG-013`) + CycloneDX `1.6+` Post-Quantum Cryptography (`PQC`) CBOM readiness verifier (`CR-044` / `FEAT-018`) exposed over `FastMCP` `stdio` (`3` disjoint tools including read-only `abstract_verify_cbom_pqc_readiness`) | `Pydantic v2` unique `rule_id` (`BUG-013`) & strict CBOM `extra="forbid"` / unique `bom_ref`, `Z3` priority-ordered effective activation (`BUG-008`) & `PQC-INV-01..05` anti-spoofing/agility proofs, real `unsat_core()`, `Hypothesis` fuzzing (`180` policy + `60` CBOM), thread-safe `DuckDB` (`BUG-009`, `cbom_pqc_audits`) | `78` offline + `1/1` live integration tests (`0` `ruff`/`mypy --strict` errors), `0` false `SAT` across `180` policy + `60` CBOM specs.<br>`docker compose run --rm auditor` (or venv `python -m abstract_ops.cegis --offline-demo`) |
| **C1: [`spanskikh/interview-ops`](https://github.com/spanskikh/interview-ops)**<br>[Architecture](https://github.com/spanskikh/interview-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/interview-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/interview-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/interview-ops/actions/workflows/ci.yml) | `v1.1.0` | Grounded Hybrid RAG (`pgvector` + `tsvector` `RRF k=60` / `InMemoryHybridEngine`) + fail-closed `CEGIS` CV & technical-claim fact-checker (`proposal=None` when unconverged, `BUG-012`) over `FastMCP` `stdio` | `Pydantic v2` date-order validator (`start_year <= end_year`), hyphen-safe longest-match lexical guard (SSOT + `job_description` + canonical lexicon, `BUG-007`, `BUG-012`), indexed `Z3` `assert_and_track` + `unsat_core()`, `Hypothesis` property tests | `54` offline + `2/2` live integration tests (`0` `ruff`/`mypy --strict` errors); live `pgvector` RRF benchmark verified on `v0.10.2`: `Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 75.41 ms`.<br>`docker compose run --rm rag-qa` (or venv `python -m interview_ops.cegis --offline-demo`) |
| **D1: [`spanskikh/hostel-ops`](https://github.com/spanskikh/hostel-ops)**<br>[Architecture](https://github.com/spanskikh/hostel-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/hostel-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/hostel-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/hostel-ops/actions/workflows/ci.yml) | `v1.1.0` | Transactional OLTP hospitality check-in, housekeeping state machine, and triple-entry accounting verifier over `FastMCP` `stdio` with non-root Docker + Postgres healthcheck (`CAPA-015`) | `Z3` iterative `unsat_core()` (`BUG-011`), cross-bed `expected_bed_id` binding (`BUG-010`), zero-sum ledger conservation + authoritative DB `clean_state` gate (`BUG-006`), rejected check-in DuckDB audit trail, optimistic SQL `WHERE clean_state = 'CLEAN'`, `PostgreSQL btree_gist` (`23P01`, `BUG-001`) | `50` offline + `2/2` live integration tests (`0` `ruff`/`mypy --strict` errors); live `FOR UPDATE` + `btree_gist` `ExclusionViolation` verified on `rhino` (`v0.10.2`): `0.0%` double-booking escape.<br>`docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline` |
| **E1: [`spanskikh/logistics-ops`](https://github.com/spanskikh/logistics-ops)**<br>[Architecture](https://github.com/spanskikh/logistics-ops/blob/main/docs/ARCHITECTURE.md) · [Profile](https://github.com/spanskikh/logistics-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/logistics-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/logistics-ops/actions/workflows/ci.yml) | `v2.1.0` | Multi-domain cross-border logistics verifier (`core/` + bounded Warehouse/Expedition/SCM engines, HS/TARIC customs, 6-carrier 320-PUDO routing & returns) + 14-state DAG FSM + `10`-tool `FastMCP` `stdio` server + unified DuckDB rollups (`FEAT-013` / `FEAT-019` / `CR-035` / `CR-045`) | Fixed-point `QF_LIA` & exact `Decimal`/`z3.RealVal` + `label_vars` `unsat_core()` proofs (`LOG-WH-01..04`, `LOG-EXP-01..04`, `LOG-SCM-01..04`, slotting, customs, MTZ acyclic routing `< 500 ms` p95), idempotent webhook FSM, thread-locked `DuckDBAuditStore`, PEP 610 SBOM | `435` offline tests (`0` `ruff`/`mypy --strict` errors), `0.0%` false-`SAT` across warehouse, expedition, SCM, customs, and 320-PUDO routing `Hypothesis` suites.<br>`docker compose run --rm logistics python -m logistics_ops.mcp_server --offline-demo` |
| **F1: [`spanskikh/telemetry-ops`](https://github.com/spanskikh/telemetry-ops)**<br>[README](https://github.com/spanskikh/telemetry-ops/blob/main/README.md) · [Profile](https://github.com/spanskikh/telemetry-ops/blob/main/docs/ENGINEERING_PROFILE.md)<br>[![CI](https://github.com/spanskikh/telemetry-ops/actions/workflows/ci.yml/badge.svg)](https://github.com/spanskikh/telemetry-ops/actions/workflows/ci.yml) | `v0.2.0`<br>*(PUBLIC)* | AIoT edge telemetry & Cold-Chain Induction & Sorter Cell verifier (`Protobuf Edition 2023` with `ActuatorAck` & W3C `traceparent`, async bidirectional `gRPC` `StreamCellControl`, localhost `Mosquitto 2.0` MQTT bridge `127.0.0.1:18883`, `ActuatorFsm`, thread-safe `DuckDB` bitemporal ledger + zstd Parquet/JSONL export, `5` disjoint `telemetry_*` `FastMCP` `stdio` tools onboarded as Hop 6 in `sandbox-init`, `FEAT-016` / `FEAT-017` / `CR-042` / `CR-043`) | Explicit-presence `Protobuf Edition 2023` (`HasField`), `Pydantic v2` (`allow_inf_nan=False`), `ActuatorFsm` (`150 ms` deadtime, `400 ms` timeout, latched `TIMEOUT_HALT`), permutation-invariant bitemporal `DuckDB` ledger with `batch_id` idempotency + idempotent migration, `Z3` SMT safety invariants (`INV-01..05` including `QF_LIA` `inv_gate_occupancy_exclusivity`), `Hypothesis` permutation & chaos suites | `44` offline + `2` live `Mosquitto 2.0`/gRPC integration tests (`0` `ruff`/`mypy --strict` errors; verified in `UAT-7`, Family 7 & Family 8 red-team `50/50`, `release_audit --all-repos --check-manifest`, and `compliance_pack`).<br>`uv sync --locked && uv run pytest -v -m "not integration"` |

---

## Core Engineering Pillars, Honest Scope & Standards Alignment

- **Zero-Trust LLM Boundaries:** Runtime product code treats LLMs strictly as untrusted proposal generators (`Pydantic v2` JSON Schema grammar decoding). Acceptance (`SAT`) or rejection (`UNSAT` + `unsat_core()` + counterexample) is decided exclusively by deterministic `Z3` SMT proofs, relational database constraints (`PostgreSQL btree_gist`), and `FastMCP` `stdio` contract tests.
- **Evaluating the Evaluator ("Who Tests the Tests?"):** In this hub repository, pure validator functions (`scan_hygiene`, `validate_changelog`, `validate_registry`, `validate_markdown_structure`, `validate_count_parity`, `validate_compliance_pack`, `validate_sdlc_freeze`, `validate_goal_traceability`) plus `cluster_manifest.json` cross-checks are verified against `42` parametrized seeded defect counterexamples alongside subprocess script and governance MCP tests (`tests/test_profile_quality.py`, `tests/test_run_logged.py`, `tests/test_governance_manifest_tool.py`). Across the six product repositories, `Z3` verifiers, `Hypothesis` property/chaos suites, and documentation quality gates verify oracle soundness and optional live local `Ollama` doc rubrics (`CAPA-006`).
- **Two-Phase Black-Box Audit Governance (`CAPA-014`..`CAPA-020`):** Major and hardening releases undergo an isolated zero-context **Phase A Discovery Audit** (`scripts/create-audit-bundle.sh` + `scripts/run_isolated_audit.sh` under `sudo -u auditor -H`), followed by regression-tested remediation (`BUG-006..015`, `FEAT-011..020`) and a **Phase B Verification Re-Audit** + portfolio hub audit before tagging/pushing.
- **Active Deterministic Controls & `v1.0.0` Regulatory Compliance Pack (`CR-032..CR-036`, `CR-041..CR-046`):**
  - **Active in `v1.0.0` + `abstract-ops` & `logistics-ops` `v2.0.0` + `telemetry-ops` `v0.2.0`:** Deterministic symbolic-boundary verification (`Z3` SMT proofs `INV-01..05`, `PQC-INV-01..05`, `LOG-WH/EXP/SCM-01..04` + `ActuatorFsm` + `Hypothesis` fuzzing/chaos/permutation/CBOM suites + 50-case static adversarial payload suite inspired by `PyRIT` taxonomy across 10 families, no LLM in the loop), W3C `trace_id`/`traceparent` & `DuckDB` relational/bitemporal/CBOM audit trails + zstd Parquet/JSONL export (`7/7` Golden Trace replays, `UAT-1..UAT-8`), SDLC HITL Git gating (`CAPA-008`), `Architect Clarify-Gate` & `ESC-01..ESC-05` escalation protocol (`CAPA-019`), machine-readable `cluster_manifest.json` SSoT with `Z3` verification (`CAPA-020` / `FEAT-020` / `CR-046`), sanitized `CycloneDX` SBOMs (`CAPA-007`, `6/6` product repos), formal regulatory compliance mapping dossier ([`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md) for **EU AI Act Art. 9, 12, 14, 15** & **ISO/IEC 42001**, `FEAT-007`), tamper-evident SHA-256 Release Evidence Bundle CLI (`python -m sandbox_init.compliance_pack`, `FEAT-008`), 7-pillar Goal-Traceability & Dual-Audience Readiness standard (`CAPA-018` / `FEAT-012`), `logistics-ops` `v2.0.0` multi-domain verification (`FEAT-013` / `FEAT-019` / `CR-035` / `CR-045`), `telemetry-ops` `v0.2.0` AIoT Hop-6 integration (`FEAT-016` / `FEAT-017` / `CR-042` / `CR-043`), `abstract-ops` `v2.0.0` PQC CBOM crypto-agility (`FEAT-018` / `CR-044`, `28` disjoint FastMCP tools cluster-wide), and 100% local runtime inference (`Ollama`) / edge brokering (`Mosquitto 2.0`) / storage (`DuckDB`, `PostgreSQL`) with zero paid cloud API keys.
  - **Explicit Scope Disclosures:** Offline CI harnesses (`httpx.MockTransport` + real `Z3` + embedded `DuckDB`) are separated from live local `Ollama` + `PostgreSQL` `@pytest.mark.integration` benchmarks. Symbolic-boundary checks do not claim neural-network perturbation proofs (`ISO/IEC 24029`), and [`docs/COMPLIANCE_PACK.md`](docs/COMPLIANCE_PACK.md) provides engineering readiness evidence rather than legal certification. During SDLC authoring and `CAPA-014` black-box audits, the developer/auditor invokes the external cloud-backed Antigravity CLI (`agy`) over OAuth on repository source/bundles; full GDPR/BDSG operational workflows (DPIA, retention, erasure) remain deploying-operator responsibilities. See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) Section 5.

---

## Author & Portfolio Brief (For Hiring Managers & Principal Architects)

**Sergei Panskikh — Senior AI QA / SDET & Neuro-Symbolic Systems Architect**

This 7-repository portfolio (`815` offline product tests across `sandbox-init` at `v1.5.0` [`154`], `interview-ops` [`54`] & `hostel-ops` [`50`] at `v1.1.0`, `abstract-ops` at `v2.1.0` [`78`], `logistics-ops` at `v2.1.0` [`435`], plus `telemetry-ops` at `v0.2.0` PUBLIC [`44`]; `890` baseline floor in `cluster_manifest.json`, `910` total offline including `95` hub governance/script/mutation checks in `spanskikh` `v1.3.0`, plus `8/8` live `@pytest.mark.integration` tests verified on `v0.10.2`, `2/2` live `Mosquitto 2.0`/gRPC integration tests in `telemetry-ops` `v0.2.0`, and `1/1` live Hop-6 integration test in `sandbox-init`, `0` `ruff` / `mypy --strict` errors, `28` disjoint `FastMCP` `stdio` tools) demonstrates deterministic verification engineering for LLM-assisted and AIoT systems: formal `Z3` SMT proofs (`unsat_core()`, `INV-01..05`, `PQC-INV-01..05`, `LOG-WH/EXP/SCM-01..04`), `ActuatorFsm` latching, `Pydantic v2` & `Protobuf Edition 2023` structural contracts, `PostgreSQL btree_gist` concurrency backstops, thread-safe & bitemporal `DuckDB` telemetry with Parquet/JSONL audit exports, bounded `CEGIS` repair, `Hypothesis` property/permutation/chaos fuzzing, sanitized `CycloneDX` SBOMs, tamper-evident SHA-256 compliance evidence bundles, 7-pillar goal-traceability verification (`CAPA-018`), and closed-loop two-phase black-box audit governance (`CAPA-014`..`CAPA-026`).
