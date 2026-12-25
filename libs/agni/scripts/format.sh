#!/bin/bash

############################################################################
# Format the agni library using ruff
# Usage: ./libs/agni/scripts/format.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNI_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

print_heading "Formatting agni"

print_heading "Running: ruff format ${AGNI_DIR}"
ruff format ${AGNI_DIR}

print_heading "Running: ruff check --select I --fix ${AGNI_DIR}"
ruff check --select I --fix ${AGNI_DIR}
