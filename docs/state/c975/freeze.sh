#!/bin/bash
# Chain 975, Part C: a frozen copy of the branch's code and store for dry runs, so that a cell merged or a rule mended
# meanwhile does not change the calls under way. Usage: bash docs/state/c975/freeze.sh   (prints its name: ../erw-c975-code/rN, outside
# the repository, since the check for held rows reads everything under runs/)
cd C:/Users/Shared/Documents/erw-c975 || exit 9
[ -z "$(git status --porcelain warehouse package | grep -v -e warehouse/connectors/ ${FREEZE_LESS:+-e "$FREEZE_LESS"})" ] || { echo "warehouse/ or package/ holds uncommitted work: commit first"; exit 1; }
n=1; while [ -e "../erw-c975-code/r$n" ]; do n=$((n+1)); done
mkdir -p "../erw-c975-code/r$n"
git archive HEAD warehouse package docs/methods docs/voice.md docs/datastandard.md docs/grids/grids.json docs/grids/grid_tables.json runs/c905/dump.py | tar -x -C "../erw-c975-code/r$n" --exclude=warehouse/output --exclude=warehouse/chat/eval || exit 1
git rev-parse --short HEAD > "../erw-c975-code/r$n/HEAD.txt"
echo "r$n $(cat ../erw-c975-code/r$n/HEAD.txt)"
