#!/usr/bin/env bash
set -euo pipefail

export PAGER=cat
export GIT_PAGER=cat
export GH_PAGER=cat

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO_ROOT}"

if [[ -z "${PYTHON_BIN:-}" ]]; then
  if [[ -x "${REPO_ROOT}/.venv/bin/python" ]]; then
    PYTHON_BIN="${REPO_ROOT}/.venv/bin/python"
  elif command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="$(command -v python3)"
  elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="$(command -v python)"
  else
    echo "ERROR: No Python interpreter found (checked PYTHON_BIN, .venv/bin/python, python3, python)." >&2
    exit 1
  fi
fi

if [[ ! -f .github/workflows/ci.yml ]]; then
  echo "ERROR: Active workflow .github/workflows/ci.yml not found (CAPA-015)." >&2
  exit 1
fi

if [[ -f docs/ci/ci.yml ]] && ! cmp -s docs/ci/ci.yml .github/workflows/ci.yml; then
  echo "ERROR: .github/workflows/ci.yml differs from docs/ci/ci.yml (CI parity drift)." >&2
  exit 1
fi

if [[ -n "$(git status --porcelain)" ]]; then
  echo "ERROR: Working tree is dirty. Review and commit changes manually before publishing." >&2
  exit 1
fi

"${PYTHON_BIN}" -m ruff check src tests
"${PYTHON_BIN}" -m mypy src tests --strict
"${PYTHON_BIN}" -m pytest -v -m "not integration"

echo "Pre-publish verification passed (active .github/workflows/ci.yml verified)."
echo "Manual human publish commands (CAPA-008 HITL Git Gate):"
echo "  gh repo edit --visibility public --accept-visibility-change-consequences && git push origin main --tags"
