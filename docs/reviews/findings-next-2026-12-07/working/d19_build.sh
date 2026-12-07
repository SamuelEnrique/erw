#!/bin/bash
# Chain 805 (s14505, part D): one local build of the part D worktree's site (erw-w2d, wip/c805-partd) under the build
# lock, the lock released whatever the build's end, data/policy/paused.json put back after. Usage: bash d19_build.sh
cd /c/Users/Shared/Documents/erw-w2d || exit 9
PY=/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe
O=/c/Users/Shared/Documents/erw-w2/runs/c805/partd
date -u
$PY scripts/buildlock.py acquire c805-partd --wait-min 3 || { echo "lock not taken"; exit 4; }
date -u
cd site || exit 9
export OPENBLAS_NUM_THREADS=1 NEXT_TELEMETRY_DISABLED=1
npm run build > $O/d19_build.out 2>&1
rc=$?
cd .. && $PY scripts/buildlock.py release c805-partd
git checkout -- site/data/policy/paused.json 2>/dev/null
date -u
echo "build exit=$rc"
tail -12 $O/d19_build.out
git status --short | head -5
