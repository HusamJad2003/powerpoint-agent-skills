#!/usr/bin/env bash
set -euo pipefail

# powerpoint-agent-skills Installer (Bash)
# Dynamically discovers and installs all 23 PowerPoint skill folders under ./skills/
# AND always installs/validates the mandatory English Guide PDF beside them.

TARGET_DIR="${HOME}/.gemini/config/skills"
DRY_RUN=0
FORCE=0

PDF_FILE_NAME="PowerPoint_Agent_Skills_Complete_Guide_EN.pdf"
PDF_DOWNLOAD_URL="https://raw.githubusercontent.com/hossam2003gad-lgtm/powerpoint-agent-skills/main/docs/${PDF_FILE_NAME}"
MIN_PDF_BYTES=10240

usage() {
  cat <<EOF
Usage: $(basename "$0") [OPTIONS]

Installs all discovered PowerPoint skills AND the mandatory English Guide PDF
(${PDF_FILE_NAME}) into the target directory.

Options:
  --target <dir>   Destination skills directory (default: ~/.gemini/config/skills)
  --dry-run        Preview actions without modifying the filesystem
  --force          Overwrite existing skill directories
  -h, --help       Show this help message

Examples:
  ./scripts/install-skills.sh --dry-run
  ./scripts/install-skills.sh --target "\${HOME}/.claude/skills" --force
EOF
}

is_valid_pdf() {
  local file="$1"
  if [[ ! -f "${file}" ]]; then
    return 1
  fi
  local size magic
  size="$(wc -c < "${file}" | tr -d '[:space:]')"
  if [[ ! "${size}" =~ ^[0-9]+$ || "${size}" -le "${MIN_PDF_BYTES}" ]]; then
    return 1
  fi
  magic="$(LC_ALL=C dd if="${file}" bs=1 count=5 2>/dev/null || true)"
  [[ "${magic}" == "%PDF-" ]]
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      if [[ $# -lt 2 ]]; then
        echo "Error: --target requires a directory argument." >&2
        exit 1
      fi
      TARGET_DIR="$2"
      shift 2
      ;;
    --target=*)
      TARGET_DIR="${1#*=}"
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --force)
      FORCE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Error: Unknown option '$1'." >&2
      usage >&2
      exit 1
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_SOURCE="${REPO_ROOT}/skills"
LOCAL_PDF="${REPO_ROOT}/docs/${PDF_FILE_NAME}"
DST_PDF="${TARGET_DIR}/${PDF_FILE_NAME}"

if [[ ! -d "${SKILLS_SOURCE}" ]]; then
  echo "Error: Skills source directory not found: ${SKILLS_SOURCE}" >&2
  exit 1
fi

DISCOVERED_SKILLS=()
while IFS= read -r entry; do
  [[ -n "${entry}" ]] && DISCOVERED_SKILLS+=("${entry}")
done < <(
  for d in "${SKILLS_SOURCE}"/*/; do
    [[ -d "${d}" ]] && basename "${d}"
  done | sort
)

if [[ "${#DISCOVERED_SKILLS[@]}" -eq 0 ]]; then
  echo "Error: No skill directories found in: ${SKILLS_SOURCE}" >&2
  exit 1
fi

MODE="INSTALL"
if [[ "${DRY_RUN}" -eq 1 ]]; then
  MODE="DRY-RUN"
fi

echo "powerpoint-agent-skills Installer"
echo "  Source     : ${SKILLS_SOURCE}"
echo "  Target     : ${TARGET_DIR}"
echo "  Discovered : ${#DISCOVERED_SKILLS[@]} skill folders"
echo "  Guide PDF  : ${PDF_FILE_NAME} (MANDATORY)"
echo "  Mode       : ${MODE}"
echo ""

if [[ "${DRY_RUN}" -eq 0 ]]; then
  mkdir -p "${TARGET_DIR}"
fi

INSTALLED=0
SKIPPED=0
INVALID=0

for skill in "${DISCOVERED_SKILLS[@]}"; do
  src="${SKILLS_SOURCE}/${skill}"
  dst="${TARGET_DIR}/${skill}"

  if [[ ! -f "${src}/SKILL.md" ]]; then
    echo "  [INVALID] ${skill} (missing SKILL.md)"
    INVALID=$((INVALID + 1))
    continue
  fi

  if [[ "${DRY_RUN}" -eq 1 ]]; then
    if [[ -e "${dst}" && "${FORCE}" -eq 0 ]]; then
      echo "  [DRY-RUN] Would skip existing: ${skill} (use --force to overwrite)"
      SKIPPED=$((SKIPPED + 1))
    elif [[ -e "${dst}" && "${FORCE}" -eq 1 ]]; then
      echo "  [DRY-RUN] Would overwrite: ${skill} -> ${dst}"
      INSTALLED=$((INSTALLED + 1))
    else
      echo "  [DRY-RUN] Would install: ${skill} -> ${dst}"
      INSTALLED=$((INSTALLED + 1))
    fi
    continue
  fi

  if [[ -e "${dst}" && "${FORCE}" -eq 0 ]]; then
    echo "  [SKIP] ${skill} already exists at ${dst} (use --force to overwrite)"
    SKIPPED=$((SKIPPED + 1))
    continue
  fi

  if [[ -e "${dst}" && "${FORCE}" -eq 1 ]]; then
    rm -rf "${dst}"
  fi

  cp -R "${src}" "${dst}"
  echo "  [OK] Installed ${skill} -> ${dst}"
  INSTALLED=$((INSTALLED + 1))
done

echo ""
# Mandatory English Guide PDF installation (no opt-out flag by default)
PDF_STATUS=""
if [[ "${DRY_RUN}" -eq 1 ]]; then
  if [[ -f "${LOCAL_PDF}" ]]; then
    local_bytes="$(wc -c < "${LOCAL_PDF}" | tr -d '[:space:]')"
    if ! is_valid_pdf "${LOCAL_PDF}"; then
      echo "  [DRY-RUN] Local mandatory PDF appears invalid (${LOCAL_PDF}); install would fail." >&2
      PDF_STATUS="local PDF invalid"
    else
      echo "  [DRY-RUN] Would copy mandatory English guide PDF (${local_bytes} bytes): ${LOCAL_PDF} -> ${DST_PDF}"
      PDF_STATUS="planned (copy local, ${local_bytes} bytes)"
    fi
  else
    echo "  [DRY-RUN] Local PDF not found; would download mandatory English guide PDF from ${PDF_DOWNLOAD_URL} -> ${DST_PDF}"
    PDF_STATUS="planned (HTTPS download)"
  fi
else
  TMP_PDF="${TARGET_DIR}/.${PDF_FILE_NAME}.tmp.$$"
  trap 'rm -f "${TMP_PDF}"' EXIT

  if [[ -f "${LOCAL_PDF}" ]]; then
    if ! is_valid_pdf "${LOCAL_PDF}"; then
      echo "FATAL: Local mandatory PDF is corrupted or invalid (expected %PDF- header and size > ${MIN_PDF_BYTES} bytes): ${LOCAL_PDF}" >&2
      exit 1
    fi
    cp -f "${LOCAL_PDF}" "${TMP_PDF}"
    echo "  [PDF] Copied local mandatory English guide PDF from ${LOCAL_PDF}"
  else
    echo "  [PDF] Local guide PDF absent; downloading mandatory English guide from ${PDF_DOWNLOAD_URL} ..."
    if command -v curl >/dev/null 2>&1; then
      if ! curl -fsSL -o "${TMP_PDF}" "${PDF_DOWNLOAD_URL}"; then
        echo "FATAL: Failed to download mandatory English guide PDF via curl from ${PDF_DOWNLOAD_URL}" >&2
        exit 1
      fi
    elif command -v wget >/dev/null 2>&1; then
      if ! wget -qO "${TMP_PDF}" "${PDF_DOWNLOAD_URL}"; then
        echo "FATAL: Failed to download mandatory English guide PDF via wget from ${PDF_DOWNLOAD_URL}" >&2
        exit 1
      fi
    else
      echo "FATAL: Local mandatory PDF not found and neither curl nor wget is available to download ${PDF_DOWNLOAD_URL}" >&2
      exit 1
    fi
  fi

  if ! is_valid_pdf "${TMP_PDF}"; then
    echo "FATAL: Mandatory PDF validation failed (missing %PDF- magic bytes or size <= ${MIN_PDF_BYTES} bytes)." >&2
    exit 1
  fi

  mv -f "${TMP_PDF}" "${DST_PDF}"
  trap - EXIT

  if ! is_valid_pdf "${DST_PDF}"; then
    echo "FATAL: Mandatory PDF validation failed at destination: ${DST_PDF}" >&2
    exit 1
  fi

  final_bytes="$(wc -c < "${DST_PDF}" | tr -d '[:space:]')"
  echo "  [OK] Mandatory English guide PDF verified -> ${DST_PDF} (${final_bytes} bytes)"
  PDF_STATUS="verified (${final_bytes} bytes)"
fi

echo ""
if [[ "${DRY_RUN}" -eq 1 ]]; then
  echo "Summary: ${INSTALLED} planned, ${SKIPPED} skipped, ${INVALID} invalid (total discovered: ${#DISCOVERED_SKILLS[@]}); Guide PDF: ${PDF_STATUS}."
else
  echo "Summary: ${INSTALLED} installed, ${SKIPPED} skipped, ${INVALID} invalid (total discovered: ${#DISCOVERED_SKILLS[@]}); Guide PDF: ${PDF_STATUS}."
fi

if [[ "${INVALID}" -gt 0 ]]; then
  exit 1
fi

exit 0
