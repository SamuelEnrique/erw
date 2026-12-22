#!/usr/bin/env bash
# Energy Research Warehouse (ERW), chain 990: the audit's local production build, under the build lock.
#   bash docs/state/c990/tools/build.sh        exit code: the build's own
cd "$(dirname "$0")/../../../.." || exit 2
PY=/c/Users/lossa/Documents/erw/.venv/Scripts/python.exe
export ANTHROPIC_API_KEY= SUPABASE_SERVICE_KEY= INTERNAL_COSTS_TOKEN= ERW_SPEND_CAP_USD=0 NEXT_TELEMETRY_DISABLED=1
"$PY" scripts/buildlock.py acquire c990 --wait-min 30 || exit 1
date -u
(cd site && npm run build) > runs/c990/build.out 2>&1
code=$?
"$PY" scripts/buildlock.py release c990
git checkout -- site/data/policy/paused.json
date -u
echo "build exit=$code"
grep -c "statement timeout" runs/c990/build.out
exit $code
