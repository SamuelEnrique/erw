#!/bin/bash
# Chain 905 (lab-desktop window 2, copied from chain 875, copied from chain 845): the events stage of Thesis Builder for one niche (warehouse/thesis/events.py), from
# this worktree's code. Reads no warehouse table. The cost ledger written is this worktree's own (ERW_LOCK_EXEMPT=1).
# The chain's spend is checked first: nothing starts at USD 18 of the cap of 20.
# Usage: bash runs/c905/events_local.sh "niche" "geography" session [more events.py arguments]
cd /c/Users/Shared/Documents/erw-w2 || exit 9
PY=/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe
$PY runs/c905/spend.py --need 0.8 || { echo "spend at USD 18, or the stage would pass USD 20, or unreadable: not started"; exit 3; }
set -a
. <(grep -E "^(ANTHROPIC_API_KEY)=" ../erw/.env | tr -d '\r')
set +a
export ERW_LOCK_EXEMPT=1 ERW_SESSION="$3" OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
niche="$1"; geo="$2"; shift 3
date -u
T0=$(date +%s)
$PY warehouse/thesis/events.py --niche "$niche" --geography "$geo" --store-dir runs/c905/events --max-usd 0.8 "$@"
rc=$?
date -u
echo "exit=$rc secs=$(( $(date +%s) - T0 ))"
git checkout -q -- warehouse/metadata/sources.csv 2>/dev/null
$PY runs/c905/spend.py
