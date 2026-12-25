#!/bin/bash
# Stills of AI power pages, one browser at a time on this machine (a folder is the lock). Usage: bash runs/c1002/look.sh <hash,hash> <outdir> [width: 1440,390]
cd /c/Users/lossa/Documents/erw-c1002 || exit 1; export MSYS_NO_PATHCONV=1
for i in $(seq 1 100); do mkdir runs/c1002/chrome.lock 2>/dev/null && break; sleep 2; [ $i = 100 ] && { echo "browser busy"; exit 1; }; done
trap 'rmdir runs/c1002/chrome.lock 2>/dev/null' EXIT INT TERM
timeout 100 node runs/c1002/film.mjs --page /thesis/${PAGE:-on-site-power-for-ai-datacenters} --hash "$1" --w "${3:-1440,390}" --out "$2" --max 9000
