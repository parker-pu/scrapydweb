#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Delete all __pycache__ directories and .pyc/.pyo files under the project,
# excluding the virtual environment and git metadata.
find . \
    \( -path './.venv' -o -path './.git' \) -prune -o \
    -type d -name '__pycache__' -exec rm -rf {} +

find . \
    \( -path './.venv' -o -path './.git' \) -prune -o \
    -type f \( -name '*.pyc' -o -name '*.pyo' \) -exec rm -f {} +

echo "Removed all __pycache__ directories and .pyc files."
