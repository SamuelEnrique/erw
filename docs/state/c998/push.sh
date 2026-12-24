#!/bin/bash
# Chain 998: held_public over docs/ and runs/ (held_fast.py: the same check, its work shared out); then the push.
# Usage: bash docs/state/c998/push.sh          from the worktree's root, with everything committed. Exit 0 pushed.
cd "$(git rev-parse --show-toplevel)" || exit 9
# a quoted passage of a fill keeps no long dash (hyphens.py), before the check that refuses one
C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe docs/state/c998/hyphens.py; git diff --quiet docs warehouse/thesis/lists || { git add -u docs warehouse/thesis/lists; git commit -qm "Chain 998: plain hyphens in quoted passages"; }
export OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
PY=../erw/.venv/Scripts/python.exe
T=C:/Users/Shared/Documents/erw/warehouse/output
# what is checked is the working tree: outside this chain's own folder it must be what is committed
[ -n "$(git status --porcelain --untracked-files=no | grep -v docs/state/c998/)" ] && { echo "tracked files are not committed"; exit 8; }
HEAD0=$(git rev-parse HEAD)      # what is checked is what is pushed: a commit made while the scan runs waits for the next push
# the cheap check first
if git diff origin/main...HEAD -- docs warehouse/thesis | grep -E '^\+' | grep -q $'\xe2\x80\x94'; then echo "an em dash in what this branch adds"; exit 7; fi
mkdir -p runs/c998
# what this branch can publish: docs/, the store's lists, and runs/ when it changes a tracked file there (the pages saved under runs/ are ignored by git and never pushed)
TOPS=docs,warehouse/thesis/lists; [ -n "$(git diff --name-only 2ed7bd480b HEAD -- runs)" ] && TOPS=$TOPS,runs
# the same check with its work shared out further when memory allows (eight took about 4 GB at the peak, 40 s against 57); other windows share this machine
W=4; [ "$(awk '/MemFree/{print $2}' /proc/meminfo)" -gt 7000000 ] && W=8
"$PY" docs/state/c975/held_fast.py --workers $W --tables "$T" --tops "$TOPS" > runs/c998/held.out 2>&1 || { cat runs/c998/held.out | cut -c1-300 | head -20; exit 1; }
tail -n 1 runs/c998/held.out
git push -q origin "$HEAD0:refs/heads/wip/c998-thesis-aipower" && echo "pushed ${HEAD0:0:10} $(date -u +%H:%M)"
