#!/usr/bin/env bash
set -euo pipefail

# powerpoint-agent-skills Installer (Bash)
# Dynamically discovers and installs all 23 PowerPoint skill folders under ./skills/ into a target directory.

TARGET_DIR="${HOME}/.gemini/config/skills"
DRY_RUN=0
FORCE=0

usage() {
  cat <<EOF
Usage: $(basename "$0") [OPTIONS]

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
if [[ "${DRY_RUN}" -eq 1 ]]; then
  echo "Summary: ${INSTALLED} planned, ${SKIPPED} skipped, ${INVALID} invalid (total discovered: ${#DISCOVERED_SKILLS[@]})."
else
  echo "Summary: ${INSTALLED} installed, ${SKIPPED} skipped, ${INVALID} invalid (total discovered: ${#DISCOVERED_SKILLS[@]})."
fi

if [[ "${INVALID}" -gt 0 ]]; then
  exit 1
fi

exit 0
