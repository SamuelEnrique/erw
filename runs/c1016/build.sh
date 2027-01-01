#!/bin/bash
# chain 1016: one site build in this worktree, under the machine build lock
cd /c/Users/Shared/Documents/erw-c1016
PY=/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe
WHO=c1016-w2
"$PY" scripts/buildlock.py acquire $WHO --wait-min 170 || exit 1
cd site; npm run build > ../runs/c1016/build.out 2>&1; code=$?
cd ..; "$PY" scripts/buildlock.py release $WHO
git checkout -- site/data/policy/paused.json
echo "build exit=$code"; exit $code
