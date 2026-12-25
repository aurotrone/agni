#!/bin/bash

############################################################################
# Run tests for the agni library
# Usage: ./libs/infra/agni_aws/scripts/test.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNI_INFRA_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

print_heading "Running tests for agni"

print_heading "Running: pytest ${AGNI_INFRA_DIR}"
pytest ${AGNI_INFRA_DIR}/tests
