#!/bin/bash

############################################################################
# Format the agnictl library using ruff
# Usage: ./libs/agnictl/scripts/format.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNICTL_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

print_heading "Formatting agnictl"

print_heading "Running: ruff format ${AGNICTL_DIR}"
ruff format ${AGNICTL_DIR}

print_heading "Running: ruff check --select I --fix ${AGNICTL_DIR}"
ruff check --select I --fix ${AGNICTL_DIR}
