#!/bin/bash
# chain 1016: as build.sh, with a waiter that looks every 2 seconds (buildlock.acquire's own poll_s): window 1's next gate
# took the lock twice between two looks of the 20 second waiter
cd /c/Users/Shared/Documents/erw-c1016
PY=/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe
WHO=c1016-w2
"$PY" -c "import sys; sys.path.insert(0, 'scripts'); import buildlock; sys.exit(buildlock.acquire('$WHO', wait_min=400, poll_s=2))" || exit 1
cd site; npm run build > ../runs/c1016/build.out 2>&1; code=$?
cd ..; "$PY" scripts/buildlock.py release $WHO
git checkout -- site/data/policy/paused.json
echo "build exit=$code"; exit $code
