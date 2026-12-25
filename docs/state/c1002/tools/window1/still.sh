#!/bin/bash
# still.sh <page> <hash> <outdir> [widths]: one browser at a time
cd /c/Users/lossa/Documents/erw-c1002 || exit 1; export MSYS_NO_PATHCONV=1
for i in $(seq 1 45); do mkdir runs/c1002/chrome.lock 2>/dev/null && break; sleep 2; [ $i = 45 ] && { echo busy; exit 1; }; done
trap 'rmdir runs/c1002/chrome.lock 2>/dev/null' EXIT INT TERM
timeout 110 node runs/c1002/film.mjs --page "$1" --hash "$2" --w "${4:-1440,390}" --out "$3" --max 9000
