#!/bin/bash
# Chain 970: push gated landing $1 (its gate log must end clean), then ready landing $2 in erw-c970b (dash and held checks, push to its wip name).
# Stops at the first step that is not clean. Starts no gate and force-pushes nothing.
cd "$(dirname "$0")/../.." || exit 9; N=$1; X=$2; W="$(cd ../erw-c970b && pwd)"
L=$(tail -n 1 runs/c970/gate$N.log); echo "$L"; echo "$L" | grep -qE 'done sha=[0-9a-f]{40} gate=0 cv_diff=0 hand=0$' || { echo "gate $N is not clean"; exit 1; }
SHA=$(echo "$L" | sed -E 's/.*sha=([0-9a-f]{40}).*/\1/'); H=$(date -u +%H%M); [ "$((10#$H))" -ge 1400 ] && [ "$((10#$H))" -lt 1615 ] && { echo "between 14:00 and 16:15 UTC"; exit 2; }
git fetch -q origin || exit 3; [ "$(git merge-tree --write-tree origin/main $SHA)" = "$(git rev-parse $SHA^{tree})" ] || { echo "merged with main, landing $N is not the tree its gate read"; exit 4; }
.venv/Scripts/python.exe scripts/freeze.py status > /dev/null || { echo "frozen"; exit 5; }
grep -q '29 pages.* 0 failed' runs/c970/snap${N}b.out || { echo "no clean before snapshot"; exit 6; }
git push -q origin $SHA:refs/heads/task/c970-land-$N 2>/dev/null; echo "push $N ${SHA:0:10}=$?"
[ "$(git ls-remote origin refs/heads/task/c970-land-$N | cut -c1-40)" = "$SHA" ] || { echo "GitHub does not hold $SHA"; exit 7; }
[ -z "$X" ] && exit 0
git -C $W checkout -q task/c970-land-$X || exit 8; git -C $W merge-base --is-ancestor $SHA HEAD || git -C $W merge -q --no-edit $SHA || exit 8
bash runs/c970/push_checked.sh $W wip/c970-land$X > runs/c970/push$X.out 2>&1; R=$?; grep -E 'dashes|held_shards|push=' runs/c970/push$X.out; echo "ready $X=$R"; exit $R
