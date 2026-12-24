#!/bin/bash
# Chain 970: cycle.sh <gated N> <next X>: before snapshot, push landing N, ready X, start X's gate, remove N's gate folder. Stops at the first step not clean.
cd "$(dirname "$0")/../.." || exit 9; N=$1; X=$2
# the data machine's run tests its commit for half an hour before it pushes: a landing that reaches main meanwhile makes its push fail (three times on 24 December 2026)
for i in $(seq 1 80); do powershell -Command "if(Get-CimInstance Win32_Process | Where-Object { \$_.Name -eq 'python.exe' -and \$_.CommandLine -match 'push_guard.py --who' }){exit 7}"; [ $? -eq 7 ] || break; [ $i -eq 1 ] && echo "waiting for the data machine's push"; sleep 45; done
SHA8=$(tail -n 1 runs/c970/gate$N.log | sed -E 's/.*sha=([0-9a-f]{8}).*/\1/')
[ -d runs/snapshots/c970-before-land$N ] && mv runs/snapshots/c970-before-land$N runs/snapshots/c970-before-land$N-aside-$(date -u +%H%M%S)   # an attempt that did not push
node site/scripts/snapshot-live.mjs take c970-before-land$N > runs/c970/snap${N}b.out 2>&1 || { echo "no before snapshot"; exit 1; }
bash runs/c970/land_go.sh $N $X || exit $?
[ -z "$X" ] || powershell -ExecutionPolicy Bypass -File runs/c970/start_gate.ps1 -N $X -Old $SHA8 || exit 1
date -u
