#!/bin/bash
# Chain 970: after landing $1 is pushed: wait (up to $2 half minutes) for GitHub's merge and Vercel's success on main's sha, then the after snapshot and the comparison.
cd "$(dirname "$0")/../.." || exit 9; N=$1; P=.venv/Scripts/python.exe
for i in $(seq 1 $2); do $P runs/c970/ghrun.py task/c970-land-$N > runs/c970/gh$N.txt 2>&1; grep -q 'code branch completed' runs/c970/gh$N.txt && ! tail -1 runs/c970/gh$N.txt | grep -q pending && break; sleep 30; done
date -u; tail -3 runs/c970/gh$N.txt; grep -q 'merge completed success' runs/c970/gh$N.txt && tail -1 runs/c970/gh$N.txt | grep -q "'success'" || { echo "not live yet"; exit 1; }
git fetch -q origin; git log -1 --format=%s origin/main | grep -q "task/c970-land-$N:" || { echo "main's head is not landing $N"; exit 2; }
[ "$(git rev-parse --short=10 origin/main)" = "$(tail -1 runs/c970/gh$N.txt | awk '{print $2}')" ] || { echo "the status read is not of main's head"; exit 3; }
node site/scripts/snapshot-live.mjs take c970-after-land$N > runs/c970/snap${N}a.out 2>&1 || exit 4; tail -n 1 runs/c970/snap${N}a.out
node site/scripts/snapshot-live.mjs compare c970-before-land$N c970-after-land$N > runs/c970/cmp$N.out 2>&1; echo "compare=$?"; grep -vE ': 0 differences$' runs/c970/cmp$N.out | tail -8
