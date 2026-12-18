# ADR-001: MCP 2.0 (`2026-07-28`) Readiness & Migration Assessment

| Field | Value |
| :--- | :--- |
| **Status** | Accepted |
| **Date** | `2026-12-18` |
| **Change Request / Feature** | `CR-055` / `FEAT-042` ([`docs/BACKLOG.md`](../BACKLOG.md)) |
| **Scope** | All `7` cluster repositories (`spanskikh`, `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `telemetry-ops`) plus 8th-repo scaffold guidance for `fin-ops` (`FEAT-038` / `CR-054`) |
| **Verified Baseline** | `1,012` offline tests (`900` product + `112` hub; `1,011` recorded in [`cluster_manifest.json`](../../cluster_manifest.json) prior to `FEAT-043` docs test), `28` product + `3` governance `FastMCP` `stdio` tools (`31` total), `mcp 2.3.0`, `fastmcp 4.2.4` / `4.2.9`, `pydantic 2.14.4`, `jsonschema 4.26.0` |

---

## 1. Context & Architectural Baseline

The `spanskikh` neuro-symbolic verification cluster operates as a local-first, zero-port `FastMCP` `stdio` architecture anchored on `hippo` and `rhino`:

- **Transport Model:** Every product server (`sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`, `logistics-ops`, `telemetry-ops`) and the local governance server (`spanskikh-governance` in `sandbox-init`) exposes tools strictly over newline-delimited JSON-RPC `stdio` subprocesses (`transport="stdio"`, `show_banner=False`), eliminating network port exposure, TLS management, and OAuth token handling in the current deployment boundary.
- **Contract & Disjointness Surface:** `28` disjoint product tools across `6` product repositories plus `3` governance tools (`check_cr_preflight`, `validate_escalation_brief`, `verify_cluster_manifest`) are verified against [`cluster_manifest.json`](../../cluster_manifest.json) via `Z3` SMT disjointness proofs and live subprocess probing (`sandbox-init/src/sandbox_init/mcp_parity.py`).
- **Verification Discipline:** All tool inputs and outputs are grounded in strict `Pydantic v2` models (`pydantic 2.14.4`) and formal `Z3` SMT checks with deterministic offline regression coverage (`1,012` offline tests across the `7`-repo cluster).

The MCP 2.0 (`2026-07-28`) specification introduces a stateless protocol profile optimized primarily for remote HTTP/Streamable-HTTP deployments, alongside tightened JSON Schema conformance, result caching metadata, multi-turn request semantics, and deprecation schedules for legacy primitives. Under `FEAT-042` / `CR-055` (`CAPA-014` discipline), Hat 1 inspected the live codebase, lockfiles, parity harness, orchestrator, and governance docs across all `7` repositories to establish an explicit **Adopt / Defer / Reject** posture rather than chasing protocol churn speculatively.

---

## 2. Adopt / Defer / Reject Decision Matrix

| MCP 2.0 Capability | Disposition | Scope / Boundary | Architectural Rationale |
| :--- | :--- | :--- | :--- |
| **`server/discover` & `subscriptions/listen`** | **Defer** | Cluster-wide (revisit on remote HTTP or long-lived daemon adoption) | Current `stdio` servers are short-lived, deterministic subprocesses spawned per supervisor hop or CLI session; static `cluster_manifest.json` + `tools/list` already provide authoritative discovery, and no push-subscription consumer exists. |
| **Header-based routing (`Mcp-Method` / `Mcp-Name`)** | **Reject for `stdio` / Defer for HTTP** | Transport layer (`stdio` rejected; future HTTP ingress deferred) | HTTP request headers do not exist on `stdio` pipes. Introducing synthetic header envelopes over `stdio` would add complexity with zero operational value. Revisit strictly as an ingress/gateway routing rule if an HTTP MCP proxy is introduced. |
| **Multi Round-Trip Requests (`MRTR` / `resultType`)** | **Defer** | Tool execution & CEGIS loops | Existing iterative refinement (`CEGIS` loops in `sandbox-init`, `abstract-ops`, `interview-ops`, `hostel-ops`) executes deterministically inside bounded server-side loops (`max_iters`) or explicit `orchestrator.py` hops. Client-driven `MRTR` state machines add protocol coupling without solving an active bottleneck. |
| **`CacheableResult` (`ttlMs` / `cacheScope`)** | **Adopt contract-only; defer runtime caching** | Tool design & response contracts | Adopt as a design-time classification rule: distinguish pure deterministic read-only/verification tools (eligible for future `ttlMs` / `cacheScope` metadata) from state-mutating tools (check-ins, webhook writes, telemetry mutations, order execution, which must remain explicitly non-cacheable). Defer implementing a runtime cache layer until measured latency justifies invalidation complexity. |
| **JSON Schema 2020-12 compatibility** | **Adopt policy baseline** | All `31` existing tools + `fin-ops` (`FEAT-038`) | `pydantic 2.14.4` already emits JSON Schema Draft 2020-12-compatible schemas and `jsonschema 4.26.0` supports `Draft202012Validator`. Adopting Draft 2020-12 as the mandatory contract baseline prevents silent schema drift and requires zero breaking wire changes. |
| **CIMD / RFC 9207 auth rules** | **Defer as pre-exposure gate for future remote HTTP** | Security perimeter (future remote HTTP only) | Client ID Metadata Documents (CIMD) and OAuth 2.0 Authorization Server Issuer Identification (`RFC 9207`) are irrelevant to local zero-port `stdio` processes. Treat them as a mandatory, non-bypassable security gate before exposing any cluster MCP server over remote HTTP. |
| **Deprecation timelines (Roots, Sampling, Logging, legacy HTTP+SSE)** | **Adopt policy audit; verified zero usage in all `7` repos** | Governance & CI hygiene across all `7` repos | Hat 1 static inspection confirmed **zero usage** of MCP Roots, Sampling, MCP Logging notifications, or legacy HTTP+SSE transports across all `7` repositories. Adopt a permanent no-introduction policy so new tools and repositories never accrue deprecated surface area. |

---

## 3. Rationale by Capability Cluster

### 3.1 Adopted Now (Low-Cost, High-Leverage Hygiene)
1. **JSON Schema 2020-12 Policy Baseline:** Standardizing on Draft 2020-12 aligns our `Pydantic v2` contract layer (`pydantic 2.14.4`) with MCP 2.0's normative schema dialect and enables automated meta-schema verification via `jsonschema 4.26.0` in a follow-up `mcp_parity.py` hardening CR.
2. **Deprecation Audit & Prohibition Policy:** Because zero repositories rely on Roots, Sampling, MCP Logging, or legacy HTTP+SSE, locking in a prohibition policy guarantees clean forward compatibility through MCP 2.0 removal windows at zero migration cost.
3. **`CacheableResult` Contract-Only Classification:** Classifying tools at contract design time (`read-only/pure verification` vs. `stateful/mutating`) prevents accidental caching of transactional or safety-critical Z3 state transitions (such as `hostel-ops` check-ins, `telemetry-ops` actuator transitions, or `fin-ops` order actions) while keeping pure verification endpoints ready for additive `ttlMs`/`cacheScope` annotations later.

### 3.2 Deferred or Rejected for `stdio` (Bounded Scope Discipline)
1. **Stateless HTTP Primitives (`Mcp-Method`/`Mcp-Name`, CIMD, `RFC 9207`, `server/discover`):** The cluster deliberately runs local `stdio` servers under `agy mcp` and `sandbox-init` supervision to minimize attack surface and stay within local RAM budgets (`hippo` / `rhino`). Implementing HTTP-only headers on `stdio` is rejected; HTTP discovery and OAuth/CIMD/`RFC 9207` auth are deferred behind an explicit pre-exposure architecture gate.
2. **Stateful Streaming & Multi-Turn Protocol Extensions (`subscriptions/listen`, `MRTR` / `resultType`):** Every existing verification tool returns a bounded, self-contained JSON verdict (`SAT`/`UNSAT`, `unsat_core`, `violations`, `trace_id`). Introducing push subscriptions or multi-round-trip continuations before a concrete latency or UX bottleneck exists would weaken determinism and complicate offline Golden Trace replay.

---

## 4. Concrete Hat 1 Inspection Findings & Follow-Up Risks

Hat 1 static and contract inspection identified five concrete technical findings in the current baseline. Because `CR-055` / `FEAT-042` is strictly Docs/ADR-only, none of these code or lockfile items are mutated in this CR; each is documented with its exact location, risk profile, and recommended follow-up action.

| ID | Finding & Location | Risk / Impact | Recommended Follow-Up |
| :--- | :--- | :--- | :--- |
| **F-01** | **Hardcoded `"2024-11-05"` handshake & ignored `nextCursor` / `capabilities`** in `sandbox-init/src/sandbox_init/mcp_parity.py` (`_handshake_and_list_tools()`, lines 403–466) | The raw JSON-RPC probe pins `"protocolVersion": "2024-11-05"`, discards the `initialize` response (`protocolVersion` and server `capabilities`), and performs a single unpaginated `tools/list` call ignoring `nextCursor`. Under MCP 2.0 negotiation or paginated tool registries, probes could negotiate stale semantics or silently miss tools beyond page 1. | Negotiate and record the server's returned `protocolVersion` and `capabilities`, assert zero deprecated capabilities (Roots/Sampling/Logging), and loop `tools/list` while `nextCursor` is non-empty (with a bounded page cap to prevent infinite loops). |
| **F-02** | **Shallow `validate_tool_schema()` without Draft 2020-12 meta-schema validation** in `sandbox-init/src/sandbox_init/mcp_parity.py` (`validate_tool_schema()`, lines 166–203) | Validation checks only non-empty `name`/`description`, `type == "object"`, `properties` dict type, and `required` string list. Malformed `$defs`, invalid keywords, or non-Draft-2020-12 constructs pass silently despite `jsonschema 4.26.0` already being present. | Upgrade `validate_tool_schema()` in a follow-up CR to run `jsonschema.Draft202012Validator.check_schema(schema)` (with explicit `$schema` dialect checks when declared) and report structured `SCHEMA_INVALID` diagnostics. |
| **F-03** | **Missing timeout wrapper & hardcoded `le=6` / `HopRepo` ceiling** in `sandbox-init/src/sandbox_init/orchestrator.py` (`HopRepo` lines 28–35, `WorkerHopResult` line 65, `OrchestrationReport` line 86, `run_supervisor_chain()` lines 1369–1379) | `stdio_client()` + `ClientSession` (`initialize()`, `list_tools()`, `call_tool()`) run without an `asyncio.wait_for(...)` timeout wrapper, allowing a stalled worker subprocess to hang supervisor orchestration indefinitely. Additionally, `HopRepo` (`Literal` of `6` repos) and `Field(ge=1, le=6)` / `Field(ge=0, le=6)` hardcode a `6`-hop ceiling that blocks onboarding `fin-ops` as Hop 7. | Wrap per-hop MCP `initialize` / `list_tools` / `call_tool` execution in a bounded `asyncio.wait_for(..., timeout=...)` guard with deterministic cleanup, and generalize hop bounds / `HopRepo` from `cluster_manifest.json` when onboarding `fin-ops` (`CR-054`). |
| **F-04** | **`fastmcp 4.2.4` vs. `4.2.9` lockfile skew under `fastmcp>=2.0.0`** across product repository `pyproject.toml` / `uv.lock` files | Loose `fastmcp>=2.0.0` lower bounds allow repositories to resolve different `fastmcp` `4.2.x` patch releases (`4.2.4` vs. `4.2.9`), creating subtle runtime divergence in schema serialization, `show_banner` handling, and upcoming MCP 2.0 protocol negotiation across `.venv` environments. | Align `fastmcp` across cluster lockfiles on a single tested minor/patch window and add a lightweight lockfile/dependency-skew check during cluster hygiene audits. |
| **F-05** | **Stale `23`-tool disjointness text** in [`DEVPROCESS.md`](../../DEVPROCESS.md) (lines 5, 106, 128) and [`GEMINI.md`](../../GEMINI.md) (line 37) | Governance narrative still cites "`23` disjoint `FastMCP` `stdio` tools (`19` `v1.0.0` baseline + `4` `telemetry_*`)" while [`cluster_manifest.json`](../../cluster_manifest.json) and live `mcp_parity.py` enforce `28` product tools + `3` `spanskikh-governance` tools (`31` total). Stale counts create onboarding confusion and risk mismatched agent assumptions (`CAPA-002`). | Synchronize the tool-count wording in [`DEVPROCESS.md`](../../DEVPROCESS.md) and [`GEMINI.md`](../../GEMINI.md) to reference `28` product + `3` governance (`31` total) tools (anchored dynamically to [`cluster_manifest.json`](../../cluster_manifest.json)) in the next governance maintenance CR. |

---

## 5. Guidance for `fin-ops` (`FEAT-038` / `CR-054`) 8th-Repo Scaffold

When scaffolding `fin-ops` (`v0.1.0`, programmable threshold trading & Limit Order Book demo on top of the `FEAT-033` State-Chart + RBAC kernel and `telemetry-ops` `fin_stream`), apply the following binding MCP 2.0 readiness rules from day one:

1. **Transport & Modeling Baseline:** Keep `FastMCP` `stdio` (`transport="stdio"`, `show_banner=False`) and strict `Pydantic v2` contracts (`ConfigDict(extra="forbid")`, fixed-point/integer monetary & tick primitives, zero unvalidated raw dicts on public tool boundaries).
2. **JSON Schema 2020-12 Clean Contracts:** Verify every `@mcp.tool()` input schema passes `jsonschema.Draft202012Validator.check_schema(...)` in `fin-ops` unit tests and avoid deprecated JSON Schema draft-04/07 idioms (`definitions` where `$defs` applies, non-standard custom keywords).
3. **Zero Deprecated MCP Primitives:** Do not register or invoke MCP Roots, Sampling, MCP Logging notifications, or legacy HTTP+SSE transports. Route all diagnostics strictly to `stderr` or `logs/` (`CAPA-003`).
4. **`CacheableResult` Contract Hygiene:** Partition `fin-ops` tools cleanly between pure read-only verification/analytics endpoints (e.g., deterministic LOB invariant checks, DuckDB capital efficiency summaries — eligible for future additive `ttlMs`/`cacheScope` metadata) and stateful simulation/execution endpoints (explicitly non-cacheable).
5. **Defer Remote/Stateful Protocol Features:** Defer Streamable HTTP transport, `Mcp-Method`/`Mcp-Name` header routing, `MRTR` / `resultType`, `subscriptions/listen`, `server/discover`, runtime caching, and CIMD / `RFC 9207` OAuth gates until a concrete remote HTTP consumer exists.
6. **Cluster Onboarding Touchpoints (`CR-054`):** When promoting `fin-ops` into the cluster orchestrator, update [`cluster_manifest.json`](../../cluster_manifest.json), extend `HopRepo` and `le=6` bounds in `sandbox-init/src/sandbox_init/orchestrator.py` (Finding **F-03**), and register `fin-ops` in `SERVER_REGISTRY` inside `sandbox-init/src/sandbox_init/mcp_parity.py`.

---

## 6. Consequences & Review Triggers

- **Immediate Impact:** Zero runtime code churn, zero dependency upgrades, and zero risk to the `1,012`-test offline baseline or the `28` product + `3` governance `FastMCP` `stdio` contract surface.
- **Follow-Up Engineering Queue:** Findings **F-01..F-05** provide a clean, scoped backlog for targeted hardening CRs (`mcp_parity.py` protocol/pagination/Draft 2020-12 validation, `orchestrator.py` timeout + dynamic hop bounds, `fastmcp` lockfile alignment, and `DEVPROCESS.md`/`GEMINI.md` 28+3 tool-count sync).
- **Re-Evaluation Triggers:** Re-open this ADR if any of the following occur:
  1. A cluster repository introduces a remote HTTP / Streamable-HTTP MCP endpoint (triggers mandatory CIMD / `RFC 9207` auth gate, `Mcp-Method`/`Mcp-Name` routing evaluation, and `server/discover` review).
  2. `fastmcp` or `mcp` SDK drops `"2024-11-05"` backward negotiation or makes MCP 2.0 capability negotiation mandatory on `stdio`.
  3. A product workflow demonstrates a measured latency or streaming requirement that cannot be satisfied by bounded single-shot JSON-RPC tool calls.
