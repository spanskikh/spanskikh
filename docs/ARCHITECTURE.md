# Neuro-Symbolic Verification Cluster Architecture (`v0.10.2`)

System architecture specification for the **`spanskikh`** 5-repository neuro-symbolic AI verification portfolio: one Single Source of Truth (SSoT) governance hub (`spanskikh/spanskikh`, `v0.10.2`) plus four interoperable `FastMCP` `stdio` verification products (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, currently tagged `v0.10.1` with `BUG-010..014` & `CAPA-015..016` open targeting `v0.10.2`).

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
    HUB["spanskikh/spanskikh (v0.10.2)\nGovernance SSoT: DEVPROCESS, RELEASES, DEFECTS_AND_CAPA, ARCHITECTURE"]

    subgraph CLUSTER["4-Hop FastMCP stdio Verification Pipeline (12 Disjoint Tools, W3C trace_id)"]
        A1["A1: sandbox-init (aa2bf73)\nSupervisor Orchestrator, Z3 Capacity Solver,\nRelease Audit CLI, Adversarial Gate, SBOM Sanitizer"]
        B1["B1: abstract-ops (311594e)\nZ3 Priority-Ordered Policy Auditor\n& Bounded CEGIS Repair"]
        C1["C1: interview-ops (7a7868b)\nHybrid RRF Retrieval & Z3 Free-Text\nAnti-Hallucination Fact Guard"]
        D1["D1: hostel-ops (dc4e07f)\nZ3 Triple-Entry Ledger, Clean-State Gate\n& PostgreSQL btree_gist (23P01)"]
        A1 -->|"Hop 1 -> Hop 2 (TRACEPARENT)"| B1
        B1 -->|"Hop 2 -> Hop 3 (SAT Gate)"| C1
        C1 -->|"Hop 3 -> Hop 4 (SAT Gate)"| D1
    end

    HUB -.->|"Governs CAPA-001..016 & Release Gates"| A1
    HUB -.->|"Governs CAPA-001..016 & Release Gates"| B1
    HUB -.->|"Governs CAPA-001..016 & Release Gates"| C1
    HUB -.->|"Governs CAPA-001..016 & Release Gates"| D1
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
| **Standalone Offline & CI Mode (`FEAT-011`)** | Single laptop or GitHub Actions runner (`python:3.12-slim` non-root `appuser` Docker image or local Python `>= 3.12` venv) | **Zero paid API keys, zero `Ollama`, zero external DB** (`httpx.MockTransport`, `InMemoryHybridEngine`, embedded `DuckDB`) | Real `Z3` SMT proofs & `unsat_core()`, `Hypothesis` property fuzzing, `FastMCP` `stdio` JSON-RPC contracts, `ThreadPoolExecutor` `DuckDB` concurrency (`BUG-009`), `25/25` deterministic adversarial payload blocks (`CR-030`), `5/5` Golden Trace replays (`CR-029`), `5/5` Business UAT (`CR-031`), `CycloneDX` SBOM hygiene (`CAPA-007`), and `*.md`/`*.py` quality gates (`197` offline product tests + `3` hub checks = `200` total). |
| **Two-Node Local Cluster Mode (`hippo` + `rhino`)** | `hippo` (`24 GiB` RAM: `Ollama` `qwen2.5-coder:7b` + `nomic-embed-text` + agent host) <-> SSH tunnel (`127.0.0.1:15432`) <-> `rhino` (`16 GiB` RAM: `PostgreSQL` + `pgvector` + `btree_gist`) | Local `Ollama` daemon + live `PostgreSQL` (`sandbox_init.topology` auto-detects host vs. container endpoints) | Live `pgvector` + `tsvector` RRF query benchmark with pre-computed embeddings (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.22 ms`), live barrier-concurrency `PostgreSQL btree_gist` `23P01` `ExclusionViolation` (`BUG-001`), live `/proc/meminfo` headroom telemetry, and grammar-constrained live `Ollama` LLM-as-a-Judge doc rubrics (`CAPA-006`). |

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
