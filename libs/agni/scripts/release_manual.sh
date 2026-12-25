#!/bin/bash

############################################################################
# Release agni to pypi
# Usage: ./libs/agni/scripts/release_manual.sh
# Note:
#   build & twine must be available in the venv
############################################################################

CURR_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGNI_DIR="$(dirname ${CURR_DIR})"
source ${CURR_DIR}/_utils.sh

main() {
  print_heading "Releasing *agni*"

  cd ${AGNI_DIR}
  print_heading "pwd: $(pwd)"

  print_heading "Proceed?"
  space_to_continue

  print_heading "Building agni"
  python3 -m build
  
  # Check if this is a pre-release version
  VERSION=$(python3 -c "import tomllib; print(tomllib.load(open('pyproject.toml', 'rb'))['project']['version'])")
  if [[ $VERSION =~ (a|b|rc|dev) ]]; then
    print_heading "⚠️  Pre-release version detected: $VERSION"
    print_heading "This will NOT become the latest version on PyPI"
  else
    print_heading "🚀 Stable release version: $VERSION"
    print_heading "This WILL become the latest version on PyPI"
  fi

  print_heading "Release agni to testpypi?"
  space_to_continue
  python3 -m twine upload --repository testpypi ${AGNI_DIR}/dist/*

  print_heading "Release agni to pypi"
  space_to_continue
  python3 -m twine upload --repository pypi ${AGNI_DIR}/dist/*
}

main "$@"
