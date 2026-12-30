#!/bin/bash
# pc.sh <slug> <out>: paper_check at both widths, two browsers side by side, about a minute
c=$(curl -s -b runs/c1002/jar.txt --max-time 100 -o /dev/null -w "%{http_code}" http://localhost:3902/thesis/$1); [ "$c" = 200 ] || { echo "page answers $c, not checked"; exit 1; }
cd /c/Users/lossa/Documents/erw-c1002; export MSYS_NO_PATHCONV=1
for i in $(seq 1 45); do mkdir runs/c1002/chrome.lock 2>/dev/null && break; sleep 2; [ $i = 45 ] && { echo busy; exit 1; }; done
trap 'rmdir runs/c1002/chrome.lock 2>/dev/null' EXIT INT TERM
node docs/state/c1002/tools/paper_check.mjs --w 1440 --base http://localhost:3902 --page /thesis/$1 > runs/c1002/$2_w.out 2>&1 & A=$!; sleep 2
node docs/state/c1002/tools/paper_check.mjs --w 390 --base http://localhost:3902 --page /thesis/$1 > runs/c1002/$2_n.out 2>&1 & B=$!
wait $A; echo "wide=$?"; wait $B; echo "narrow=$?"; grep -hE -A2 "^FAIL|failed|all pass" runs/c1002/$2_w.out runs/c1002/$2_n.out | cut -c1-600
