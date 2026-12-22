#!/bin/bash
# Chain 970: next_gate.sh <gated N> <next X>: with gate N clean, ready X on N's gated commit and start X's gate; lands nothing.
cd "$(dirname "$0")/../.." || exit 9; N=$1; X=$2; W="$(cd ../erw-c970b && pwd)"
L=$(tail -n 1 runs/c970/gate$N.log); echo "$L" | grep -qE 'done sha=[0-9a-f]{40} gate=0 cv_diff=0 hand=0$' || { echo "gate $N is not clean"; exit 1; }
SHA=$(echo "$L" | sed -E 's/.*sha=([0-9a-f]{40}).*/\1/')
git -C $W checkout -q task/c970-land-$X || exit 8; git -C $W merge-base --is-ancestor $SHA HEAD || git -C $W merge -q --no-edit $SHA || exit 8
bash runs/c970/push_checked.sh $W wip/c970-land$X > runs/c970/push$X.out 2>&1; R=$?; grep -E 'dashes|held_shards|push=' runs/c970/push$X.out; [ $R -eq 0 ] || exit $R
powershell -ExecutionPolicy Bypass -File runs/c970/start_gate.ps1 -N $X -Old ${SHA:0:8}
