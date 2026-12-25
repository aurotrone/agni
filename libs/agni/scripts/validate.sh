#!/bin/bash

############################################################################
# Validate the agni library using ruff and mypy
# Usage: ./libs/agni/scripts/validate.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNI_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

print_heading "Validating agni"

print_heading "Running: ruff check ${AGNI_DIR}"
ruff check ${AGNI_DIR}

print_heading "Running: mypy ${AGNI_DIR} --config-file ${AGNI_DIR}/pyproject.toml"
mypy ${AGNI_DIR} --config-file ${AGNI_DIR}/pyproject.toml
