#!/usr/bin/env bash
set -euo pipefail

export PAGER=cat
export GIT_PAGER=cat
export GH_PAGER=cat

usage() {
  cat <<'EOF' >&2
Usage: run_isolated_audit.sh <repo_name> [--execute | --stage-only | --dry-run] [--effort low|medium|high|xhigh]

Environment overrides:
  PROJECTS_ROOT  Parent directory containing target repositories (default: <spanskikh>/..)
  BUNDLE_SCRIPT  Path to executable bundle generator (default: <script_dir>/create-audit-bundle.sh)
  AUDITOR_USER   Dedicated OS account for isolated audits (default: auditor)

Prerequisites (GNU/Linux):
  bash, GNU coreutils (stat, id, mktemp, readlink), glibc getent,
  sudo -u <auditor> (for --stage-only/--execute),
  and agy CLI on AUDITOR_USER PATH (for --execute).
EOF
}

if [[ $# -lt 1 ]]; then
  usage
  exit 2
fi

REPO_NAME="$1"
shift

if [[ ! "${REPO_NAME}" =~ ^[A-Za-z0-9._-]+$ ]] || [[ "${REPO_NAME}" == "." ]] || [[ "${REPO_NAME}" == ".." ]]; then
  echo "[isolated-audit] Error: invalid repo_name '${REPO_NAME}' (must match ^[A-Za-z0-9._-]+$ and not be '.' or '..')." >&2
  exit 2
fi

MODE="--stage-only"
EFFORT="high"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --execute|--stage-only|--dry-run)
      MODE="$1"
      shift
      ;;
    --effort)
      if [[ $# -lt 2 ]]; then
        echo "[isolated-audit] Error: --effort requires a value (low|medium|high|xhigh)." >&2
        exit 2
      fi
      EFFORT="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "[isolated-audit] Error: unknown option: $1" >&2
      usage
      exit 2
      ;;
  esac
done

case "${EFFORT}" in
  low|medium|high|xhigh)
    ;;
  *)
    echo "[isolated-audit] Error: invalid --effort '${EFFORT}' (expected low|medium|high|xhigh)." >&2
    exit 2
    ;;
esac

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
PROJECTS_ROOT="${PROJECTS_ROOT:-$(cd "${SCRIPT_DIR}/../.." && pwd -P)}"
REPO_DIR="${PROJECTS_ROOT}/${REPO_NAME}"
BUNDLE_SCRIPT="${BUNDLE_SCRIPT:-${SCRIPT_DIR}/create-audit-bundle.sh}"

if [[ ! -d "${REPO_DIR}" ]]; then
  echo "[isolated-audit] Error: repository directory not found: ${REPO_DIR}" >&2
  exit 1
fi

if [[ ! -x "${BUNDLE_SCRIPT}" ]]; then
  echo "[isolated-audit] Error: bundle script not executable: ${BUNDLE_SCRIPT}" >&2
  exit 1
fi

AUDITOR_USER="${AUDITOR_USER:-auditor}"
AUDITOR_HOME="$(getent passwd "${AUDITOR_USER}" | cut -d: -f6 || true)"

get_dir_mode() {
  local dir="$1"
  if [[ -n "${dir}" && -d "${dir}" ]]; then
    stat -c '%a' "${dir}"
  else
    echo "missing"
  fi
}

check_mode_700() {
  local label="$1"
  local dir="$2"
  local expected_owner="$3"
  if [[ ! -d "${dir}" ]]; then
    echo "[isolated-audit] Error: ${label} directory not found: ${dir}" >&2
    exit 1
  fi
  local mode owner
  mode="$(stat -c '%a' "${dir}")"
  if [[ "${mode}" != "700" ]]; then
    echo "[isolated-audit] Error: ${label} (${dir}) mode is ${mode}; expected 700 (run chmod 700)." >&2
    exit 1
  fi
  owner="$(stat -c '%U' "${dir}")"
  if [[ "${owner}" != "${expected_owner}" ]]; then
    echo "[isolated-audit] Error: ${label} (${dir}) owner is '${owner}'; expected '${expected_owner}'." >&2
    exit 1
  fi
}

DEV_HOME_MODE="$(get_dir_mode "${HOME}")"
AUDITOR_HOME_MODE="$(get_dir_mode "${AUDITOR_HOME}")"

if [[ "${MODE}" == "--dry-run" ]]; then
  PLANNED_TS="<YYYYMMDD-HHMMSS-PID>"
  PLANNED_BUNDLE="${REPO_DIR}/audits/${REPO_NAME}-bundle-${PLANNED_TS}.md"
  PLANNED_PROMPT="${REPO_DIR}/audits/${REPO_NAME}-audit-prompt-${PLANNED_TS}.md"
  PLANNED_REPORT="${REPO_NAME}-audit-report-${PLANNED_TS}.md"
  if [[ -n "${AUDITOR_HOME}" ]]; then
    AUDITOR_STATUS="present (${AUDITOR_HOME})"
    PLANNED_INBOX="${AUDITOR_HOME}/inbox"
    PLANNED_OUTBOX="${AUDITOR_HOME}/outbox/${PLANNED_REPORT}"
  else
    AUDITOR_STATUS="missing (OS user '${AUDITOR_USER}' not found)"
    PLANNED_INBOX="<~${AUDITOR_USER}>/inbox"
    PLANNED_OUTBOX="<~${AUDITOR_USER}>/outbox/${PLANNED_REPORT}"
  fi
  echo "[isolated-audit] DRY-RUN summary (side-effect-free; no files written):"
  echo "  repo:                ${REPO_NAME}"
  echo "  repo_dir:            ${REPO_DIR}"
  echo "  bundle_script:       ${BUNDLE_SCRIPT}"
  echo "  planned_bundle:      ${PLANNED_BUNDLE}"
  echo "  planned_prompt:      ${PLANNED_PROMPT}"
  echo "  auditor_user:        ${AUDITOR_USER}"
  echo "  auditor_user_status: ${AUDITOR_STATUS}"
  echo "  home_mode:           ${DEV_HOME_MODE}"
  echo "  auditor_home_mode:   ${AUDITOR_HOME_MODE}"
  echo "  inbox:               ${PLANNED_INBOX}"
  echo "  outbox:              ${PLANNED_OUTBOX}"
  echo "  dest_report:         ${REPO_DIR}/audits/${PLANNED_REPORT}"
  echo "  effort:              ${EFFORT}"
  exit 0
fi

if [[ -z "${AUDITOR_HOME}" ]]; then
  echo "[isolated-audit] Error: OS user '${AUDITOR_USER}' does not exist; create dedicated user with chmod 700 home first." >&2
  exit 1
fi

CURRENT_USER="$(id -un)"
if [[ "${AUDITOR_USER}" == "${CURRENT_USER}" ]]; then
  echo "[isolated-audit] Error: AUDITOR_USER ('${AUDITOR_USER}') must differ from current user ('${CURRENT_USER}'); self-audit is forbidden." >&2
  exit 1
fi

AUDITOR_UID="$(id -u "${AUDITOR_USER}" 2>/dev/null || true)"
if [[ -z "${AUDITOR_UID}" || "${AUDITOR_UID}" == "0" ]]; then
  echo "[isolated-audit] Error: AUDITOR_USER ('${AUDITOR_USER}') must be a non-root user (uid != 0)." >&2
  exit 1
fi

HOME_REAL="$(cd "${HOME}" && pwd -P)"
PROJECTS_REAL="$(cd "${PROJECTS_ROOT}" && pwd -P)"
REPO_REAL="$(cd "${REPO_DIR}" && pwd -P)"
if [[ ! -d "${AUDITOR_HOME}" ]]; then
  echo "[isolated-audit] Error: auditor HOME directory not found: ${AUDITOR_HOME}" >&2
  exit 1
fi
AUDITOR_HOME_REAL="$(readlink -f "${AUDITOR_HOME}" 2>/dev/null || (cd "${AUDITOR_HOME}" && pwd -P))"
if [[ "${AUDITOR_HOME_REAL}" == "${HOME_REAL}" ]]; then
  echo "[isolated-audit] Error: auditor HOME (${AUDITOR_HOME_REAL}) must differ from developer HOME (${HOME_REAL})." >&2
  exit 1
fi
REPO_PARENT_REAL="$(dirname "${REPO_REAL}")"

check_mode_700 "developer HOME" "${HOME_REAL}" "${CURRENT_USER}"
check_mode_700 "auditor HOME" "${AUDITOR_HOME_REAL}" "${AUDITOR_USER}"
if [[ "${PROJECTS_REAL}" != "${HOME_REAL}" && "${PROJECTS_REAL}" != "${HOME_REAL}/"* ]]; then
  check_mode_700 "PROJECTS_ROOT (outside HOME)" "${PROJECTS_REAL}" "${CURRENT_USER}"
fi
if [[ "${REPO_REAL}" != "${HOME_REAL}" && "${REPO_REAL}" != "${HOME_REAL}/"* && "${REPO_PARENT_REAL}" != "${HOME_REAL}" && "${REPO_PARENT_REAL}" != "${PROJECTS_REAL}" ]]; then
  check_mode_700 "REPO parent (outside HOME)" "${REPO_PARENT_REAL}" "${CURRENT_USER}"
fi

if ! command -v sudo >/dev/null 2>&1; then
  echo "[isolated-audit] Error: sudo is required for OS-isolated staging/execution." >&2
  exit 1
fi

echo "[isolated-audit] Generating fresh audit bundle for '${REPO_NAME}'..."
BUNDLE_OUTPUT="$("${BUNDLE_SCRIPT}" "${REPO_DIR}")"
echo "${BUNDLE_OUTPUT}"

BUNDLE_PATH="$(printf '%s\n' "${BUNDLE_OUTPUT}" | sed -n 's/^Bundle: \(.*\) ([^)]*)$/\1/p')"
PROMPT_PATH="$(printf '%s\n' "${BUNDLE_OUTPUT}" | sed -n 's/^Prompt: \(.*\) (expects report: [^)]*)$/\1/p')"
REPORT_NAME="$(printf '%s\n' "${BUNDLE_OUTPUT}" | sed -n 's/^Prompt: .* (expects report: \([^)]*\))$/\1/p')"

if [[ -z "${BUNDLE_PATH}" || -z "${PROMPT_PATH}" || -z "${REPORT_NAME}" ]]; then
  echo "[isolated-audit] Error: failed to parse bundle/prompt paths from generator output." >&2
  exit 1
fi

if [[ ! -f "${BUNDLE_PATH}" || ! -f "${PROMPT_PATH}" ]]; then
  echo "[isolated-audit] Error: generated bundle or prompt file missing on disk." >&2
  exit 1
fi

BUNDLE_BASE="$(basename "${BUNDLE_PATH}")"
PROMPT_BASE="$(basename "${PROMPT_PATH}")"
INBOX_DIR="${AUDITOR_HOME_REAL}/inbox"
OUTBOX_DIR="${AUDITOR_HOME_REAL}/outbox"
DEST_REPORT="${REPO_DIR}/audits/${REPORT_NAME}"

AUDIT_PROMPT="Read ${INBOX_DIR}/${PROMPT_BASE} and ${INBOX_DIR}/${BUNDLE_BASE} only. Follow every requirement in the audit prompt strictly with zero prior context and output the complete Markdown audit report for ${REPORT_NAME} directly to stdout."

CLEANUP_SANDBOX=0
TMP_REPORT=""
cleanup_on_exit() {
  if [[ -n "${TMP_REPORT}" && -f "${TMP_REPORT}" ]]; then
    rm -f "${TMP_REPORT}"
  fi
  if [[ "${CLEANUP_SANDBOX}" -eq 1 && -n "${INBOX_DIR:-}" && -n "${OUTBOX_DIR:-}" ]]; then
    sudo -u "${AUDITOR_USER}" -H bash -c '
      if [[ -d "$1" ]]; then find "$1" -mindepth 1 -delete; fi
      if [[ -d "$2" ]]; then find "$2" -mindepth 1 -delete; fi
    ' _ "${INBOX_DIR}" "${OUTBOX_DIR}" >/dev/null 2>&1 || true
  fi
}
trap cleanup_on_exit EXIT

stage_readonly_file() {
  local src="$1"
  local dst="$2"
  sudo -u "${AUDITOR_USER}" -H bash -c '
    set -euo pipefail
    umask 077
    rm -f "$1"
    cat > "$1"
    chmod 0400 "$1"
  ' _ "${dst}" < "${src}"
}

echo "[isolated-audit] Cleaning ${INBOX_DIR}/* and ${OUTBOX_DIR}/* under user '${AUDITOR_USER}'..."
sudo -u "${AUDITOR_USER}" -H bash -c '
  set -euo pipefail
  mkdir -p "$1" "$2"
  find "$1" -mindepth 1 -delete
  find "$2" -mindepth 1 -delete
' _ "${INBOX_DIR}" "${OUTBOX_DIR}"

if [[ "${MODE}" == "--execute" ]]; then
  CLEANUP_SANDBOX=1
fi

echo "[isolated-audit] Staging ONLY ${BUNDLE_BASE} and ${PROMPT_BASE} into ${INBOX_DIR}/..."
stage_readonly_file "${BUNDLE_PATH}" "${INBOX_DIR}/${BUNDLE_BASE}"
stage_readonly_file "${PROMPT_PATH}" "${INBOX_DIR}/${PROMPT_BASE}"

if [[ "${MODE}" == "--stage-only" ]]; then
  Q_USER="$(printf '%q' "${AUDITOR_USER}")"
  Q_INBOX="$(printf '%q' "${INBOX_DIR}")"
  Q_EFFORT="$(printf '%q' "${EFFORT}")"
  Q_PROMPT="$(printf '%q' "${AUDIT_PROMPT}")"
  Q_OUTBOX_FILE="$(printf '%q' "${OUTBOX_DIR}/${REPORT_NAME}")"
  Q_AUDITS_DIR="$(printf '%q' "${REPO_DIR}/audits")"
  Q_DEST_REPORT="$(printf '%q' "${DEST_REPORT}")"
  echo "[isolated-audit] Staged. Run manually:"
  printf "  sudo -u %s -H bash -lc 'cd \"\$1\" && PAGER=cat GIT_PAGER=cat GH_PAGER=cat agy --mode plan --effort \"\$2\" --output-format text -p \"\$3\" > \"\$4\"' _ %s %s %s %s\n" \
    "${Q_USER}" "${Q_INBOX}" "${Q_EFFORT}" "${Q_PROMPT}" "${Q_OUTBOX_FILE}"
  printf "  mkdir -p %s && sudo -u %s -H cat %s > %s\n" \
    "${Q_AUDITS_DIR}" "${Q_USER}" "${Q_OUTBOX_FILE}" "${Q_DEST_REPORT}"
  exit 0
fi

echo "[isolated-audit] Executing OS-isolated zero-context audit as '${AUDITOR_USER}' (effort=${EFFORT})..."
sudo -u "${AUDITOR_USER}" -H bash -lc '
  set -euo pipefail
  if ! command -v agy >/dev/null 2>&1; then
    echo "[isolated-audit] Error: agy CLI not found on auditor PATH." >&2
    exit 1
  fi
  cd "$1"
  PAGER=cat GIT_PAGER=cat GH_PAGER=cat agy --mode plan --effort "$2" --output-format text -p "$3" > "$4"
' _ "${INBOX_DIR}" "${EFFORT}" "${AUDIT_PROMPT}" "${OUTBOX_DIR}/${REPORT_NAME}"

mkdir -p "${REPO_DIR}/audits"
TMP_REPORT="$(mktemp "${REPO_DIR}/audits/.${REPORT_NAME}.tmp.XXXXXX")"
if ! sudo -u "${AUDITOR_USER}" -H cat "${OUTBOX_DIR}/${REPORT_NAME}" > "${TMP_REPORT}"; then
  rm -f "${TMP_REPORT}"
  TMP_REPORT=""
  echo "[isolated-audit] Error: failed to retrieve audit report from ${OUTBOX_DIR}/${REPORT_NAME}." >&2
  exit 1
fi
if [[ ! -s "${TMP_REPORT}" ]]; then
  rm -f "${TMP_REPORT}"
  TMP_REPORT=""
  echo "[isolated-audit] Error: audit report is empty: ${DEST_REPORT}" >&2
  exit 1
fi
FIRST_LINE="$(head -n 1 "${TMP_REPORT}")"
if [[ "${FIRST_LINE}" != "# Audit Report: ${REPO_NAME}"* ]]; then
  rm -f "${TMP_REPORT}"
  TMP_REPORT=""
  echo "[isolated-audit] Error: audit report missing required header '# Audit Report: ${REPO_NAME}': ${FIRST_LINE}" >&2
  exit 1
fi
mv -f "${TMP_REPORT}" "${DEST_REPORT}"
TMP_REPORT=""
REPORT_LINES="$(awk 'END{print NR}' "${DEST_REPORT}")"
echo "[isolated-audit] Saved report to ${DEST_REPORT} (${REPORT_LINES} lines)."
