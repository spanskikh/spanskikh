#!/usr/bin/env bash
set -euo pipefail

export PAGER=cat
export GIT_PAGER=cat
export GH_PAGER=cat

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <repo_name> [--execute | --stage-only | --dry-run] [--effort low|medium|high|xhigh]" >&2
  exit 2
fi

REPO_NAME="$1"
shift

MODE="--stage-only"
EFFORT="high"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --execute|--stage-only|--dry-run)
      MODE="$1"
      shift
      ;;
    --effort)
      EFFORT="$2"
      shift 2
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 2
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECTS_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
REPO_DIR="${PROJECTS_ROOT}/${REPO_NAME}"
BUNDLE_SCRIPT="${PROJECTS_ROOT}/create-audit-bundle.sh"

if [[ ! -d "${REPO_DIR}" ]]; then
  echo "[isolated-audit] Error: repository directory not found: ${REPO_DIR}" >&2
  exit 1
fi

if [[ ! -x "${BUNDLE_SCRIPT}" ]]; then
  echo "[isolated-audit] Error: bundle script not executable: ${BUNDLE_SCRIPT}" >&2
  exit 1
fi

AUDITOR_USER="auditor"
AUDITOR_HOME="$(getent passwd "${AUDITOR_USER}" | cut -d: -f6 || true)"
if [[ -z "${AUDITOR_HOME}" ]]; then
  AUDITOR_HOME="/tmp/auditor-sandbox"
fi

echo "[isolated-audit] Generating fresh audit bundle for '${REPO_NAME}'..."
BUNDLE_OUTPUT="$("${BUNDLE_SCRIPT}" "${REPO_DIR}")"
echo "${BUNDLE_OUTPUT}"

BUNDLE_PATH="$(printf '%s\n' "${BUNDLE_OUTPUT}" | awk '/^Bundle:/ {print $2}')"
PROMPT_PATH="$(printf '%s\n' "${BUNDLE_OUTPUT}" | awk '/^Prompt:/ {print $2}')"
REPORT_NAME="$(printf '%s\n' "${BUNDLE_OUTPUT}" | sed -n 's/.*expects report: \([^)]*\)).*/\1/p')"

if [[ -z "${BUNDLE_PATH}" || -z "${PROMPT_PATH}" || -z "${REPORT_NAME}" ]]; then
  echo "[isolated-audit] Error: failed to parse bundle/prompt paths from generator output." >&2
  exit 1
fi

BUNDLE_BASE="$(basename "${BUNDLE_PATH}")"
PROMPT_BASE="$(basename "${PROMPT_PATH}")"
INBOX_DIR="${AUDITOR_HOME}/inbox"
OUTBOX_DIR="${AUDITOR_HOME}/outbox"
DEST_REPORT="${REPO_DIR}/audits/${REPORT_NAME}"

AUDIT_PROMPT="Read ${INBOX_DIR}/${PROMPT_BASE} and ${INBOX_DIR}/${BUNDLE_BASE} only. Follow every requirement in the audit prompt strictly with zero prior context and output the complete Markdown audit report for ${REPORT_NAME}."

if [[ "${MODE}" == "--dry-run" ]]; then
  echo "[isolated-audit] DRY-RUN summary:"
  echo "  repo:        ${REPO_NAME}"
  echo "  bundle:      ${BUNDLE_PATH}"
  echo "  prompt:      ${PROMPT_PATH}"
  echo "  inbox:       ${INBOX_DIR}"
  echo "  outbox:      ${OUTBOX_DIR}/${REPORT_NAME}"
  echo "  dest_report: ${DEST_REPORT}"
  echo "  effort:      ${EFFORT}"
  exit 0
fi

echo "[isolated-audit] Cleaning ${INBOX_DIR}/* and ${OUTBOX_DIR}/* under user '${AUDITOR_USER}'..."
sudo -u "${AUDITOR_USER}" -H bash -lc '
  mkdir -p "$1" "$2" &&
  find "$1" -mindepth 1 -delete &&
  find "$2" -mindepth 1 -delete
' _ "${INBOX_DIR}" "${OUTBOX_DIR}"

echo "[isolated-audit] Staging ONLY ${BUNDLE_BASE} and ${PROMPT_BASE} into ${INBOX_DIR}/..."
sudo install -o "${AUDITOR_USER}" -g "${AUDITOR_USER}" -m 0400 "${BUNDLE_PATH}" "${INBOX_DIR}/${BUNDLE_BASE}"
sudo install -o "${AUDITOR_USER}" -g "${AUDITOR_USER}" -m 0400 "${PROMPT_PATH}" "${INBOX_DIR}/${PROMPT_BASE}"

if [[ "${MODE}" == "--stage-only" ]]; then
  echo "[isolated-audit] Staged. Run manually:"
  echo "  sudo -u ${AUDITOR_USER} -H bash -lc 'cd \"\$HOME/inbox\" && agy --mode plan --effort ${EFFORT} --output-format text -p \"...\"'"
  exit 0
fi

echo "[isolated-audit] Executing OS-isolated zero-context audit as '${AUDITOR_USER}' (effort=${EFFORT})..."
sudo -u "${AUDITOR_USER}" -H bash -lc '
  cd "$1" &&
  PAGER=cat GIT_PAGER=cat GH_PAGER=cat agy --mode plan --effort "$2" --output-format text -p "$3" > "$4"
' _ "${INBOX_DIR}" "${EFFORT}" "${AUDIT_PROMPT}" "${OUTBOX_DIR}/${REPORT_NAME}"

sudo cat "${OUTBOX_DIR}/${REPORT_NAME}" > "${DEST_REPORT}"
echo "[isolated-audit] Saved report to ${DEST_REPORT} ($(wc -l < "${DEST_REPORT}") lines)."
