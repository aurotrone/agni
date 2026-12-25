#!/bin/bash

############################################################################
# Run tests for the agni library
# Usage: ./libs/agni/scripts/test.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNI_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

print_heading "Running tests for agni"

print_heading "Running: pytest ${AGNI_DIR} with coverage"
pytest ${AGNI_DIR}/tests/unit --cov=${AGNI_DIR}/agni --cov-report=term-missing --cov-report=html
