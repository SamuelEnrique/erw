#!/bin/bash
# Chain 905 (lab-desktop window 2, copied from chain 875): a saved Thesis Builder run assembled again by this worktree's code, no model call
# (run.py --assemble-from). The tables are read from the main checkout with chain 825's corrected copies, as run_local.sh.
# Usage: bash runs/c905/assemble.sh STATE.json [label]
cd /c/Users/Shared/Documents/erw-w2 || exit 9
PY=/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe
export ERW_LOCK_EXEMPT=1 OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
export THESIS_TABLE_OVER=C:/Users/Shared/Documents/erw-w2/runs/c875/tables
date -u
$PY warehouse/thesis/run.py --assemble-from "$1" --in-dir C:/Users/Shared/Documents/erw/warehouse/output --state-dir runs/c905/state
rc=$?
echo "exit=$rc"
git checkout -q -- warehouse/metadata/sources.csv 2>/dev/null
L=$(ls -t warehouse/output/logs/thesis_run_*.log | head -1)
echo "log=$L"
