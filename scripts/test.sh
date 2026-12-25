#!/bin/bash

############################################################################
# Run tests for all libraries
# Usage: ./scripts/test.sh
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(dirname "${CURR_DIR}")"
AGNI_DIR="${REPO_ROOT}/libs/agni"
source ${CURR_DIR}/_utils.sh

print_heading "Running tests with coverage for all libraries"

# agni-infra is not part of the dev venv; it tests in its own CI job.
source ${AGNI_DIR}/scripts/test.sh

# Combine coverage reports (optional)
coverage combine
coverage report
coverage html -d coverage_report
