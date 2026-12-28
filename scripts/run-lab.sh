#!/usr/bin/env bash
# Run one lab end to end: seed -> checker must FAIL -> reference solution -> checker must PASS.
# usage: scripts/run-lab.sh 03
set -euo pipefail
cd "$(dirname "$0")/.."
lab=$(ls -d labs/"$1"-*/)
lab=${lab%/}
echo "== $lab: seed"
python labs/lablib.py seed "$lab"
echo "== $lab: checker before the solution (expected to fail)"
if python -m pytest -q "$lab/check_lab.py" >/dev/null 2>&1; then
  echo "checker passed before the solution: the checker is too weak" >&2
  exit 1
fi
echo "== $lab: reference solution"
python labs/lablib.py solve "$lab"
echo "== $lab: checker"
python -m pytest -q "$lab/check_lab.py"
