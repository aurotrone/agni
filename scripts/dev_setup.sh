#!/bin/bash

############################################################################
#
#    Agni Development Setup
#
#    Creates .venv with agnictl and agni installed in editable mode,
#    with the same dependencies as the demo environment for local
#    development and cookbooks, including tests, formatting and validation.
#    Provider-SDK test dependencies live in ./scripts/test_setup.sh.
#
#    Usage: ./scripts/dev_setup.sh
#
############################################################################

set -euo pipefail

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "${CURR_DIR}")"
AGNI_DIR="${REPO_ROOT}/libs/agni"
AGNICTL_DIR="${REPO_ROOT}/libs/agnictl"
VENV_DIR="${REPO_ROOT}/.venv"

# Colors
ORANGE='\033[38;5;208m'
DIM='\033[2m'
BOLD='\033[1m'
NC='\033[0m'

echo ""
echo -e "${ORANGE}"
cat << 'BANNER'
     █████╗  ██████╗ ███╗   ██╗ ██████╗
    ██╔══██╗██╔════╝ ████╗  ██║██╔═══██╗
    ███████║██║  ███╗██╔██╗ ██║██║   ██║
    ██╔══██║██║   ██║██║╚██╗██║██║   ██║
    ██║  ██║╚██████╔╝██║ ╚████║╚██████╔╝
    ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝ ╚═════╝
BANNER
echo -e "${NC}"
echo -e "    ${DIM}Development Setup${NC}"
echo ""

# Preflight
if [[ -n "${VIRTUAL_ENV:-}" ]]; then
    echo "    Deactivate your current venv first."
    exit 1
fi

if ! command -v uv &> /dev/null; then
    echo "    uv not found. Install: https://docs.astral.sh/uv/"
    exit 1
fi

# Setup
echo -e "    ${DIM}Removing old environment...${NC}"
echo -e "    ${DIM}> rm -rf ${VENV_DIR}${NC}"
rm -rf "${VENV_DIR}"

echo ""
echo -e "    ${DIM}Creating Python 3.12 venv...${NC}"
echo -e "    ${DIM}> uv venv ${VENV_DIR} --python 3.12${NC}"
uv venv "${VENV_DIR}" --python 3.12 --quiet

# One resolve for both editables: the local agnictl satisfies agni's
# agnictl dependency, so nothing is pulled from PyPI for it.
echo ""
echo -e "    ${DIM}Installing agnictl[dev] and agni[demo] in editable mode...${NC}"
echo -e "    ${DIM}> uv pip install -e libs/agnictl[dev] -e libs/agni[demo]${NC}"
uv pip install --python "${VENV_DIR}/bin/python" -e "${AGNICTL_DIR}[dev]" -e "${AGNI_DIR}[demo]" --quiet

ACTIVATE_CMD="source .venv/bin/activate"
CLIPBOARD_MSG=""
if command -v pbcopy &> /dev/null; then
    if printf '%s' "${ACTIVATE_CMD}" | pbcopy 2>/dev/null; then
        CLIPBOARD_MSG="(Copied to clipboard. Just paste and hit enter.)"
    fi
elif command -v xclip &> /dev/null; then
    if printf '%s' "${ACTIVATE_CMD}" | xclip -selection clipboard 2>/dev/null; then
        CLIPBOARD_MSG="(Copied to clipboard. Just paste and hit enter.)"
    fi
fi

echo ""
echo -e "    ${BOLD}Done.${NC}"
echo ""
echo -e "    ${DIM}Activate:${NC}  ${ACTIVATE_CMD}"
echo -e "    ${DIM}Cookbook:${NC}  python cookbook/<folder>/<file>.py"
echo -e "    ${DIM}Test:${NC}      pytest libs/agni/tests/unit"
echo -e "    ${DIM}Validate:${NC}  ./scripts/format.sh && ./scripts/validate.sh"
echo ""
if [[ -n "$CLIPBOARD_MSG" ]]; then
    echo -e "    ${DIM}${CLIPBOARD_MSG}${NC}"
    echo ""
fi
