#!/bin/bash
# Chain 975: held_public over docs/ and runs/ in parts that do not depend on each other, at the same time; then the push.
# Usage: bash docs/state/c975/push.sh          from the worktree's root, with everything committed. Exit 0 pushed.
cd "$(git rev-parse --show-toplevel)" || exit 9
export OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
PY=../erw/.venv/Scripts/python.exe
T=C:/Users/Shared/Documents/erw/warehouse/output
[ -n "$(git status --porcelain --untracked-files=no)" ] && { echo "tracked files are not committed"; exit 8; }
mkdir -p runs/c975
rest=$(git ls-files docs | grep -E '\.(csv|json|geojson|xlsx|zip)$' | cut -d/ -f1-3 | sort -u | grep -v '^docs/state/c920$' | paste -sd,)
"$PY" warehouse/held_public.py --only docs/state/c920/ --tables "$T" > runs/c975/held_a.out 2>&1 & a=$!
"$PY" warehouse/held_public.py --only "$rest" --tables "$T" > runs/c975/held_b.out 2>&1 & b=$!
"$PY" C:/Users/Shared/Documents/erw/runs/c900/held_public_runs.py runs -- --tables "$T" > runs/c975/held_c.out 2>&1 & c=$!
bad=0
wait $a || { bad=1; echo "docs/state/c920: a find or an error"; }
wait $b || { bad=1; echo "docs, the rest: a find or an error"; }
wait $c || { bad=1; echo "runs: a find or an error"; }
tail -qn 1 runs/c975/held_a.out runs/c975/held_b.out runs/c975/held_c.out | cut -c1-200
if [ $bad -ne 0 ]; then grep -hE "new|error|Error" runs/c975/held_?.out | head -20 | cut -c1-300; exit 1; fi
if git diff origin/main...HEAD -- docs warehouse/thesis | grep -E '^\+' | grep -q $'\xe2\x80\x94'; then echo "an em dash in what this branch adds"; exit 7; fi
git push -q origin HEAD:wip/c975-thesis-store && echo "pushed $(git rev-parse --short HEAD) $(date -u +%H:%M)"
