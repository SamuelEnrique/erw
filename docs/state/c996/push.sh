#!/bin/bash
# Chain 996: held_public over docs/ (chain 975's held_fast.py: the same check, its work shared out); then the push.
# Usage: bash docs/state/c996/push.sh          from the worktree's root, with everything committed. Exit 0 pushed.
cd "$(git rev-parse --show-toplevel)" || exit 9
export OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe
T=C:/Users/Shared/Documents/erw/warehouse/output
BASE=a59c791218      # this chain's first commit: origin/wip/c975-thesis-store merged into origin/wip/c995-judgment
# what is checked is the working tree: it must be what is committed
[ -n "$(git status --porcelain --untracked-files=no)" ] && { echo "tracked files are not committed"; exit 8; }
# this chain changes nothing under site/ or warehouse/
[ -n "$(git diff --name-only $BASE HEAD -- site warehouse)" ] && { echo "a file under site/ or warehouse/ is changed"; exit 6; }
HEAD0=$(git rev-parse HEAD)      # what is checked is what is pushed
# the cheap check first: no em dash in what this chain adds
if git diff $BASE HEAD -- docs | grep -E '^\+' | grep -q $'\xe2\x80\x94'; then echo "an em dash in what this chain adds"; exit 7; fi
mkdir -p runs/c996
"$PY" docs/state/c975/held_fast.py --tables "$T" --tops docs > runs/c996/held.out 2>&1 || { cut -c1-300 runs/c996/held.out | head -20; exit 1; }
tail -n 1 runs/c996/held.out
git push -q origin "$HEAD0:refs/heads/wip/c996-thesis-best" && echo "pushed ${HEAD0:0:10} $(date -u +%H:%M)"
