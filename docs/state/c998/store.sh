#!/bin/bash
# Chain 998: the store built again from the fillers' parts, the mends and the second readers' marks. Run from the worktree's root: bash docs/state/c998/store.sh PART [PART ...]
# The order of the parts matters: the first part that names a company keeps its cells; a part named mend_X takes their place. Every part needs marks/PART_marks.json.
# It makes again only files it made itself: lists/fill1.json, sheet1.json and marks1.json, cards.json and cards_dropped.json. Nothing here calls a model.
PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe
D=docs/state/c998; L=$D/agent/aipower/lists
export PYTHONIOENCODING=utf-8
for p in "$@"; do for f in $D/fills/$p.json $D/fills/${p}_cards.json $D/marks/${p}_sheet.json $D/marks/${p}_marks.json; do [ -f $f ] || { echo "missing $f"; exit 1; }; done; done
rm -f $L/fill1.json $L/sheet1.json $L/marks1.json $D/cards.json $D/cards_dropped.json
$PY $D/combine.py fill $L/fill1.json "$@" > runs/c998/fill1.out || { tail -3 runs/c998/fill1.out; exit 1; }
head -1 runs/c998/fill1.out
bash $D/course.sh > runs/c998/course1.out 2>&1
[ -f $L/sheet1.json ] || { tail -5 runs/c998/course1.out; exit 1; }
$PY $D/combine.py join $L/sheet1.json $L/marks1.json "$@" || exit 1
for p in "$@"; do $PY $D/cards.py merge $D/fills/${p}_cards.json --marks $D/marks/${p}_cards_marks.json || exit 1; done | tail -1
bash $D/course.sh; echo "course=$?"
