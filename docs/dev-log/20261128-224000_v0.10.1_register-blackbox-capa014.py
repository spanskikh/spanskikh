# Target: docs/DEFECTS_AND_CAPA.md
"""Historical dev-log patch registering BUG-006..009, CAPA-014, and FEAT-011."""

from __future__ import annotations

from pathlib import Path


def main(target: Path | None = None) -> int:
    """Apply the historical BUG-006..009/CAPA-014 patch idempotently."""
    docs_dir = Path(__file__).resolve().parents[2] / "docs"
    default_path = (
        docs_dir / "BACKLOG.md"
        if (docs_dir / "BACKLOG.md").is_file()
        else docs_dir / "DEFECTS_AND_CAPA.md"
    )
    capa_path = default_path if target is None else target
    text = capa_path.read_text(encoding="utf-8")
    if "BUG-006" in text:
        print("[dev-log] BUG-006 already present; skipping historical patch.")
        return 0

    matrix_anchor = (
        "| **BUG-005** | `sandbox-init` (`CR-024` / `v0.9.1`) "
        "| Medium (CI Portability & Registry Drift) |"
    )
    resolved_cell = "| **RESOLVED / VERIFIED (`v0.10.1`)** "
    new_matrix_rows = (
        "| **BUG-009** | `sandbox-init`, `abstract-ops` (`v0.10.1`) "
        "| Medium (DuckDB Concurrency & Path Init) "
        f"{resolved_cell}"
        "| Opening per-request `duckdb.connect()` file handles without locking or "
        "`mkdir(parents=True)` causes `duckdb.IOException` under concurrent MCP "
        "calls or missing directories. "
        "| Unsynchronized per-call `duckdb.connect()` without directory bootstrap "
        "or thread lock. | **CAPA-014** |\n"
        "| **BUG-008** | `abstract-ops` (`v0.10.1`) "
        "| High (Unsound Z3 Priority Semantics) "
        f"{resolved_cell}"
        "| Pairwise `ALLOW`/`DENY` conflict check ran only when "
        "`r1.priority == r2.priority`, and shadowing ignored intermediate "
        "opposite-effect rules. "
        "| Z3 verifier modeled rules independently rather than priority-ordered "
        "effective activation. | **CAPA-014** |\n"
        "| **BUG-007** | `interview-ops` (`v0.10.1`) "
        "| High (Anti-Hallucination Bypass) "
        f"{resolved_cell}"
        "| `global_vocab` only indexed candidate SSOT skills and LLM-reported "
        "`missing_required_skills`, allowing unverified `job_description` skills "
        "sneaked into `bullet_text` to pass as `SAT`; `start_year <= end_year` "
        "was unvalidated. "
        "| Lexical guard omitted `job_description` tokens and canonical skill "
        "lexicon; Pydantic lacked date-order validator. | **CAPA-014** |\n"
        "| **BUG-006** | `hostel-ops` (`v0.10.1`) "
        "| High (DB State Bypass / TOCTOU) "
        f"{resolved_cell}"
        "| `audit_hostel_checkin` and `ingest_operator_checkin_note` discarded "
        "live PostgreSQL `clean_state`, trusting caller-supplied "
        "`event.room_status`, and `commit_verified_checkin` updated "
        "`clean_state` without `WHERE clean_state = 'CLEAN'`. "
        "| Authoritative DB bed state was unpacked as `_` instead of passed into "
        "Z3 and guarded in SQL `UPDATE`. | **CAPA-014** |\n"
    )
    text = text.replace(matrix_anchor, new_matrix_rows + matrix_anchor, 1)

    details_anchor = "\n---\n\n## Feature Backlog (FEAT-XXX)"
    status_line = "- **Status:** **RESOLVED / VERIFIED (`v0.10.1`)**\n"
    new_details_block = (
        "\n\n### BUG-006: Authoritative DB `clean_state` Bypass in Check-In Gate "
        "(`hostel-ops`, `v0.10.1`)\n"
        f"{status_line}"
        "- **Symptom:** Independent Black-Box audit (`2026-11-28`) revealed "
        "`audit_hostel_checkin` and `ingest_operator_checkin_note` unpacked "
        "`_, bookings = store.fetch_bed_state_and_bookings(...)`, verifying only "
        "caller-supplied `event.room_status`, while `commit_verified_checkin` "
        "executed unconditional `UPDATE beds SET clean_state = 'DIRTY'`.\n"
        "- **Root Cause:** Live database `clean_state` was discarded before "
        "calling `verify_checkin_event`, and the SQL `UPDATE` lacked an "
        "optimistic `WHERE clean_state = 'CLEAN'` guard.\n"
        "- **Fix:** Pass authoritative `db_room_state` from PostgreSQL into "
        "`verify_checkin_event` (enforcing `db_room_state == \"CLEAN\"` and "
        "`event.room_status == db_room_state`), guard `commit_verified_checkin` "
        "with `WHERE bed_id = %s AND clean_state = 'CLEAN'`, and tighten "
        "`test_live_gist_concurrency.py` ledger assertions to the winning "
        "`booking_id`.\n\n"
        "### BUG-007: Unverified Job-Description Skill Sneak-In & Date Order Gap "
        "(`interview-ops`, `v0.10.1`)\n"
        f"{status_line}"
        "- **Symptom:** Independent Black-Box audit (`2026-11-28`) found "
        "`verify_against_ssot` built `global_vocab` solely from candidate SSOT "
        "skills and LLM-supplied `missing_required_skills`, permitting unverified "
        "skills from `job_description` sneaked into `bullet_text` to pass as "
        "`SAT`, and `ExperienceRecord` / `ResumeClaim` allowed "
        "`start_year > end_year`.\n"
        "- **Root Cause:** Lexical extractor lacked `job_description` vocabulary "
        "and canonical tech lexicon inputs, and Pydantic models lacked a "
        "`start_year <= end_year` validator.\n"
        "- **Fix:** Pass `job_description` and canonical tech lexicon into "
        "`verify_against_ssot`, enforce `start_year <= end_year` via Pydantic "
        "`@model_validator`, and add `Hypothesis` property tests + CEGIS "
        "failure-path tests.\n\n"
        "### BUG-008: Incomplete Priority Semantics in Policy Verifier "
        "(`abstract-ops`, `v0.10.1`)\n"
        f"{status_line}"
        "- **Symptom:** Independent Black-Box audit (`2026-11-28`) showed "
        "`verify_policy_ruleset` only checked `ALLOW`/`DENY` collisions at equal "
        "priorities (`r1.priority == r2.priority`) and evaluated rule shadowing "
        "without accounting for higher-priority opposite-effect rules.\n"
        "- **Root Cause:** Pairwise checks compared raw rule conditions instead "
        "of effective activation under priority precedence.\n"
        "- **Fix:** Encode priority-ordered effective activation "
        "(`cond_i AND NOT OR_{p_k > p_i} cond_k`) in Z3, separate mock-transport "
        "benchmark metrics from live LLM CEGIS claims in documentation, and align "
        "`max_iters` defaults.\n\n"
        "### BUG-009: Unsynchronized Per-Call `DuckDB` File Connections & Missing "
        "Parent Dir (`sandbox-init`, `abstract-ops`, `v0.10.1`)\n"
        f"{status_line}"
        "- **Symptom:** Independent Black-Box audit (`2026-11-28`) identified "
        "`duckdb.IOException` lock conflicts under concurrent FastMCP tool calls "
        "and missing parent directory errors when `AUDIT_DB_PATH` points outside "
        "`/app/data/`.\n"
        "- **Root Cause:** File-backed `DuckDB` connections were opened per "
        "request without `Path(db_path).parent.mkdir(parents=True, exist_ok=True)` "
        "or process/thread synchronization.\n"
        "- **Fix:** Create parent directories on store initialization, serialize "
        "file-backed `DuckDB` writes with a `threading.Lock` (with retry backoff), "
        "and add concurrent write tests.\n\n"
        "### CAPA-014: Mandatory Black-Box Audit, Full-Tree `*.py` Hygiene & "
        "Honest SMT Claims (`v0.10.1`)\n"
        f"{status_line}"
        "- **Triggering Incident (`2026-11-28` Black-Box Audit):** Independent "
        "zero-context audits across all 4 product repositories uncovered "
        "`BUG-006..009`, Russian docstrings in `src/`/`tests/` missed by "
        "`*.md`-only scans, 4x duplicated `[0.6.0]` sections in `CHANGELOG.md`, "
        "hardcoded `cegis_iterations = 2` in `UAT-2`, ceremonial Z3 ground checks "
        "without `unsat_core()` diagnostics, and local-cluster-coupled "
        "`Dockerfile`/`docker-compose.yml`/`README.md` setups.\n"
        "- **Preventive Rules:**\n"
        "  1. **Mandatory Pre-Major Black-Box Audit:** Execute an isolated "
        "zero-context audit (`create-audit-bundle.sh`) across every repository "
        "before major release tags (`v1.0.0`).\n"
        "  2. **Full-Tree `*.py` Cyrillic & Artifact Hygiene Gate:** Extend "
        "`test_docs_quality.py` and `release_audit.py` to scan all tracked "
        "`*.py` files for Cyrillic characters (`CAPA-002`) and reject duplicate "
        "`CHANGELOG.md` release headers.\n"
        "  3. **Authentic SMT Diagnostics & Honest Benchmarking:** Extract real "
        "Z3 `unsat_core()` / tracking assertions in verifiers, replace hardcoded "
        "UAT/mock metrics with genuine bounded loop execution, and explicitly "
        "distinguish mock-transport harnesses from live LLM runs in "
        "documentation.\n"
        "  4. **Standalone Zero-Knowledge Onboarding (`FEAT-011`):** Every "
        "product repository must build cleanly from public base images "
        "(`python:3.12-slim`) with self-contained `docker-compose.yml`, "
        "business-first `README.md`, environment variable tables, and an "
        "offline/sample demo command."
    )
    text = text.replace(details_anchor, new_details_block + details_anchor, 1)

    new_feat_row = (
        "\n| **FEAT-011** | Track A & B (Zero-Knowledge Onboarding & Remediation) "
        "| All 4 dev repos, `spanskikh` "
        "| **Standalone Clean-Slate Containers, Business-First READMEs & "
        "Black-Box Remediation (`BUG-006..009`, `CAPA-014`):** "
        "Replace private base images with `python:3.12-slim`, make "
        "`docker-compose.yml` self-contained, lead `README.md` with business "
        "problem + local `uv`/`pip` setup + env vars + offline sample demo, fix "
        "`BUG-006..009`, deduplicate `CHANGELOG.md`, and enforce `CAPA-014`. "
        "| `v0.10.1` (Pre-1.0 Patch) | **RESOLVED / VERIFIED (`v0.10.1`)** |"
    )
    if "**FEAT-011**" not in text:
        text = text.rstrip("\n") + new_feat_row + "\n"

    capa_path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
