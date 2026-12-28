#!/usr/bin/env bash
# Validate the end state of this lab (exit code 0 = done).
set -euo pipefail
exec python -m pytest -q "$(dirname "$0")/check_lab.py" "$@"
