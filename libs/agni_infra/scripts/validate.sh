#!/bin/bash

############################################################################
# Validate the agni_aws library using ruff and mypy
# Usage: ./libs/infra/agni_aws/scripts/validate.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNI_INFRA_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

print_heading "Validating agni_infra"

print_heading "Running: ruff check ${AGNI_INFRA_DIR}"
ruff check ${AGNI_INFRA_DIR}

print_heading "Running: mypy ${AGNI_INFRA_DIR} --config-file ${AGNI_INFRA_DIR}/pyproject.toml"
mypy ${AGNI_INFRA_DIR} --config-file ${AGNI_INFRA_DIR}/pyproject.toml
