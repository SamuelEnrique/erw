#!/bin/bash
# Chain 905 (lab-desktop window 2, copied from chain 875, copied from chain 845): one Thesis Builder run from this worktree's code, the form of runs/c825/run_local.sh.
# The warehouse's tables are read (never written) from the main checkout, with chain 825's corrected copies
# (runs/c825/tables: the reactor fleet, row 57; Berkeley Lab's medians, row 58) read in their place until window 1 lands
# those rows. The cost ledger written is this worktree's own (ERW_LOCK_EXEMPT=1, as chains 805 and 825 ran). The chain's
# spend is checked first: no run starts at USD 18 of the cap of 20.
# Usage: bash runs/c905/run_local.sh "niche" "geography" session [more run.py arguments]
cd /c/Users/Shared/Documents/erw-w2 || exit 9
PY=/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe
$PY runs/c905/spend.py --need 1.0 || { echo "spend at USD 18, or a run would pass USD 20, or unreadable: not started"; exit 3; }
set -a
. <(grep -E "^(ANTHROPIC_API_KEY|EIA_API_KEY|SUPABASE_URL|SUPABASE_SERVICE_KEY|SUPABASE_DB_URL)=" ../erw/.env | tr -d '\r')
set +a
export ERW_LOCK_EXEMPT=1 ERW_SESSION="$3" OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
export THESIS_TABLE_OVER=C:/Users/Shared/Documents/erw-w2/runs/c875/tables
niche="$1"; geo="$2"; shift 3
date -u
T0=$(date +%s)
$PY warehouse/thesis/run.py --niche "$niche" --geography "$geo" --in-dir C:/Users/Shared/Documents/erw/warehouse/output \
    --state-dir runs/c905/state --evidence-store file --max-usd 1.0 "$@"
rc=$?
date -u
echo "exit=$rc secs=$(( $(date +%s) - T0 ))"
git checkout -q -- warehouse/metadata/sources.csv 2>/dev/null
$PY runs/c905/spend.py
