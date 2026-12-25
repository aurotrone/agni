#!/bin/bash

############################################################################
# Format the agni_aws library using ruff
# Usage: ./libs/infra/agni_aws/scripts/format.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNI_INFRA_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

print_heading "Formatting agni_infra"

print_heading "Running: ruff format ${AGNI_INFRA_DIR}"
ruff format ${AGNI_INFRA_DIR}

print_heading "Running: ruff check --select I --fix ${AGNI_INFRA_DIR}"
ruff check --select I --fix ${AGNI_INFRA_DIR}
