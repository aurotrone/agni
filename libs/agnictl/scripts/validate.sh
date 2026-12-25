#!/bin/bash

############################################################################
# Validate the agnictl library using ruff and mypy
# Usage: ./libs/agnictl/scripts/validate.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNICTL_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

print_heading "Validating agnictl"

print_heading "Running: ruff check ${AGNICTL_DIR}"
ruff check ${AGNICTL_DIR}

print_heading "Running: mypy ${AGNICTL_DIR}/agnictl --config-file ${AGNICTL_DIR}/pyproject.toml"
mypy ${AGNICTL_DIR}/agnictl --config-file ${AGNICTL_DIR}/pyproject.toml
