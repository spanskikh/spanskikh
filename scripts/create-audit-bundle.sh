#!/usr/bin/env bash
set -euo pipefail

export PAGER=cat
export GIT_PAGER=cat
export GH_PAGER=cat

TARGET_DIR="${1:-$PWD}"
if [[ ! -d "${TARGET_DIR}" ]]; then
  echo "[audit-bundle] Error: target directory not found: ${TARGET_DIR}" >&2
  exit 1
fi

TARGET_DIR="$(cd "${TARGET_DIR}" && pwd -P)"
PROJ="$(basename "${TARGET_DIR}")"
TS="$(date +%Y%m%d-%H%M%S)-$$"
AUDIT_DIR="${TARGET_DIR}/audits"
mkdir -p "${AUDIT_DIR}"

OUT="${AUDIT_DIR}/${PROJ}-bundle-${TS}.md"
PROMPT_FILE="${AUDIT_DIR}/${PROJ}-audit-prompt-${TS}.md"
REPORT_NAME="${PROJ}-audit-report-${TS}.md"

IS_GIT_WORKTREE=0
if command -v git >/dev/null 2>&1; then
  GIT_TOP="$(git -C "${TARGET_DIR}" rev-parse --show-toplevel 2>/dev/null || true)"
  if [[ -n "${GIT_TOP}" ]] && [[ "$(cd "${GIT_TOP}" && pwd -P)" == "${TARGET_DIR}" ]]; then
    IS_GIT_WORKTREE=1
  fi
fi

is_excluded_path() {
  local rel="${1#./}"
  local base
  base="$(basename "${rel}")"
  case "${rel}" in
    .git|.git/*|audits|audits/*|logs|logs/*|data|data/*|.venv|.venv/*|venv|venv/*|htmlcov|htmlcov/*)
      return 0
      ;;
    __pycache__|__pycache__/*|*/__pycache__|*/__pycache__/*|\
    .mypy_cache|.mypy_cache/*|*/.mypy_cache|*/.mypy_cache/*|\
    .pytest_cache|.pytest_cache/*|*/.pytest_cache|*/.pytest_cache/*|\
    .ruff_cache|.ruff_cache/*|*/.ruff_cache|*/.ruff_cache/*|\
    .hypothesis|.hypothesis/*|*/.hypothesis|*/.hypothesis/*)
      return 0
      ;;
  esac
  case "${base}" in
    .env|.env.*|*~)
      return 0
      ;;
  esac
  return 1
}

is_included_file() {
  local base
  base="$(basename "$1")"
  case "${base}" in
    *.py|*.md|*.toml|*.yml|*.yaml|*.sql|*.sh|*.json|*.cfg|*.txt|.gitignore|Dockerfile*|Makefile|LICENSE)
      return 0
      ;;
  esac
  return 1
}

compute_fence() {
  local file="$1"
  local max_bt fence_len
  max_bt="$(awk '{
    s = $0
    while (match(s, /`+/)) {
      if (RLENGTH > m) m = RLENGTH
      s = substr(s, RSTART + RLENGTH)
    }
  } END { print m + 0 }' "${file}")"
  fence_len=5
  if [[ "${max_bt}" -ge "${fence_len}" ]]; then
    fence_len=$((max_bt + 1))
  fi
  printf '%*s' "${fence_len}" '' | tr ' ' '`'
}

list_bundle_files() {
  if [[ "${IS_GIT_WORKTREE}" -eq 1 ]]; then
    git -c core.quotepath=false ls-files -z --cached --others --exclude-standard \
      | LC_ALL=C sort -zu \
      | while IFS= read -r -d '' rel; do
      [[ -f "${rel}" ]] || continue
      if is_excluded_path "${rel}"; then
        continue
      fi
      if is_included_file "${rel}"; then
        printf './%s\0' "${rel}"
      fi
    done
  else
    find . \
      \( -path './.git' -o -path './audits' -o -path './logs' -o -path './data' \
         -o -path './.venv' -o -path './venv' -o -path './htmlcov' \
         -o -name '__pycache__' -o -name '.mypy_cache' -o -name '.pytest_cache' \
         -o -name '.ruff_cache' -o -name '.hypothesis' -o -name '.env' -o -name '.env.*' \) -prune \
      -o -type f -not -name '*~' \
      \( -name "*.py" -o -name "*.md" -o -name "*.toml" -o -name "*.yml" \
         -o -name "*.yaml" -o -name "*.sql" -o -name "*.sh" -o -name "*.json" \
         -o -name "*.cfg" -o -name "*.txt" -o -name "Dockerfile*" \
         -o -name ".gitignore" -o -name "Makefile" -o -name "LICENSE" \) -print0 | LC_ALL=C sort -z
  fi
}

list_tree_entries() {
  if [[ "${IS_GIT_WORKTREE}" -eq 1 ]]; then
    echo "."
    git -c core.quotepath=false ls-files -z --cached --others --exclude-standard \
      | LC_ALL=C sort -zu \
      | while IFS= read -r -d '' rel; do
      [[ -e "${rel}" ]] || continue
      if is_excluded_path "${rel}"; then
        continue
      fi
      printf './%s\n' "${rel}"
    done
  else
    find . \
      \( -path './.git' -o -path './audits' -o -path './logs' -o -path './data' \
         -o -path './.venv' -o -path './venv' -o -path './htmlcov' \
         -o -name '__pycache__' -o -name '.mypy_cache' -o -name '.pytest_cache' \
         -o -name '.ruff_cache' -o -name '.hypothesis' -o -name '.env' -o -name '.env.*' \) -prune \
      -o -not -name '*~' -print | sort
  fi
}

(
  cd "${TARGET_DIR}"
  echo "# Repository Bundle: ${PROJ} (${TS})"
  printf '\n## Directory Tree\n```text\n'
  list_tree_entries
  printf '```\n\n## Files\n'
  list_bundle_files | while IFS= read -r -d '' f; do
    base="$(basename "${f}")"
    if [[ "${base}" == ".gitignore" || "${base}" == "LICENSE" ]]; then
      ext="text"
    elif [[ "${base}" == "Makefile" ]]; then
      ext="makefile"
    elif [[ "${base}" == Dockerfile* ]]; then
      ext="dockerfile"
    elif [[ "${base}" == *.* ]]; then
      ext="${base##*.}"
    else
      ext="text"
    fi
    fence="$(compute_fence "${f}")"
    printf '\n---\n### File: `%s`\n%s%s\n' "${f#./}" "${fence}" "${ext}"
    cat "${f}"
    printf '\n%s\n' "${fence}"
  done
) > "${OUT}"

if [[ -d "${TARGET_DIR}/src" ]]; then
  CODE_SCOPE_TEXT='actual code in `src/`, scripts in `scripts/`, and assertions in `tests/`'
else
  CODE_SCOPE_TEXT='actual scripts in `scripts/`, configuration files, and assertions in `tests/` (this repository has no `src/` directory)'
fi

cat << END_PROMPT > "${PROMPT_FILE}"
You are reviewing a public GitHub repository bundle attached to this message. You have zero prior context about the author or the project ecosystem.

Perform a strict, objective audit from three distinct perspectives. Skip introductory pleasantries, praise, and filler—go straight to findings.

### Deliverable Requirement
In automated CLI mode (such as \`agy --mode plan --output-format text\`), output the complete Markdown audit report directly to stdout starting with \`# Audit Report: ${PROJ} (${REPORT_NAME})\` so the runner can capture it verbatim into \`${REPORT_NAME}\`. When running interactively in a file-capable UI, deliver the complete Markdown report as \`${REPORT_NAME}\`.

### Perspective 1: Prospective End-User / Integrator (Zero-Knowledge Onboarding)
Assume you landed on this repository to solve a real-world operational or business problem, not to study academic concepts.
1. **The 30-Second Value Test:** From \`README.md\` alone, is it immediately clear what business problem this software solves, who the end-user is, and what the concrete input -> action -> output workflow looks like? Quote exact lines where clarity breaks down.
2. **Clean-Slate Reproducibility:** Trace the installation and execution steps from the documentation against \`pyproject.toml\`, config files, and repository code/scripts. Identify missing prerequisites (databases, local LLM runtimes, environment variables, OS packages, external services) that are required by the code but omitted or buried in the docs.
3. **Time-to-First-Demo:** How obvious is it to run an end-to-end demo on sample data? What is the very first command or step that will fail for a newcomer?

### Perspective 2: Senior Hiring Manager / Staff AI QA Architect (Technical Due Diligence)
Assume you are evaluating the author as a candidate for a Senior AI QA / Systems Architect role based solely on this artifact.
1. **Marketing-to-Code Drift:** Cross-check every architectural, formal-verification, or compliance claim in the documentation (e.g., neuro-symbolic invariants, Z3/SMT verification, schema enforcement, regulatory standards) against ${CODE_SCOPE_TEXT}. Flag any stubs, dead code, overstated claims, or unverified guarantees.
2. **Test Suite Rigor:** Evaluate whether \`tests/\` actually verify business invariants, concurrency/failure edge cases, and negative paths, or mostly test trivial happy-path scaffolding.
3. **Top-3 Blockers:** Identify the 3 most critical issues in documentation, architecture, or code quality that would prevent you from advancing this candidate or approving this repository for a \`v1.0.0\` release.

### Perspective 3: Goal-Traceability & External-Audience Readiness (\`CAPA-018\`)
Verify all 7 mandatory pillars across the repository's public documentation (\`README.md\`, \`docs/ENGINEERING_PROFILE.md\`, \`docs/ARCHITECTURE.md\`, and hub \`docs/PRODUCT_GUIDE.md\` / \`docs/COMPLIANCE_PACK.md\` if present):
1. **Explicit Business & Technical Goals:** Clear problem statement, target persona, and guaranteed formal invariant.
2. **Implicit Constraints & Non-Claims:** Hardware/RAM budgets, zero-cost/local-first bounds, and regulatory/safety non-claims (mock vs. live, SDLC vs. runtime operator, legal/GDPR boundaries).
3. **Success Criteria:** Quantifiable pass/fail exit gates (\`SAT\`/\`UNSAT\`, recall/latency thresholds, false-\`SAT\` escape rate, hygiene/release gates).
4. **Risks & Concrete Mitigations:** Failure modes paired with deterministic mitigations (\`Z3\`, \`Pydantic v2\`, \`btree_gist\`, \`CEGIS\`, \`CAPA\` gates).
5. **Tests & Metrics:** Explicit traceability from risks and criteria to \`PyTest\`, \`Hypothesis\`, \`Z3\`, seeded mutations, and empirical benchmarks.
6. **External Demo Scenario — Business / Hiring Manager Track:** Concise, jargon-free ROI and risk-reduction walkthrough with zero internal \`CR-NNN\`/\`BUG-NNN\`/\`CAPA-NNN\`/\`FEAT-NNN\` leakage.
7. **External Demo Scenario — Technical / Systems Architect Track:** Deep, reproducible CLI/MCP/Docker/Z3/DB walkthrough with concrete runnable commands and expected formal evidence.

Include a compact **7-Pillar Coverage Table** (\`Pillar | Status (Pass / Partial / Fail) | Evidence / Gap\`) in \`${REPORT_NAME}\`, and flag any missing pillar, broken Goal -> Risk -> Mitigation -> Test traceability link, or jargon-heavy Business demo track.

### Output Format inside \`${REPORT_NAME}\`
Report every finding using this exact structure:
- **[Severity: Critical | Major | Minor]**
- **Location:** exact file path and section/function name
- **Finding:** concise, evidence-backed description
- **Minimal Fix:** concrete action required to resolve it
END_PROMPT

LINES="$(wc -l < "${OUT}" | tr -d '[:space:]')"
SIZE="$(du -h "${OUT}" | cut -f1)"
echo "Bundle: ${OUT} (${LINES} lines, ${SIZE})"
echo "Prompt: ${PROMPT_FILE} (expects report: ${REPORT_NAME})"
