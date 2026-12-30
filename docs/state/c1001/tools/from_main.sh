#!/usr/bin/env bash
# Chain 1001: copies of main's page files, which the grid and board pages are built from. bash docs/state/c1001/tools/from_main.sh
# Reads git only (origin/main as last fetched); writes runs/c1001/main/ (ignored by git) and the commit beside it. Nothing else is touched.
cd "$(dirname "$0")/../../../.." || exit 2
out=runs/c1001/main; mkdir -p "$out/mix" "$out/demand" "$out/trade"
sha=$(git rev-parse --short=10 origin/main) || exit 1
get() { git show "$sha:site/data/$1" > "$out/$2" || { echo "not in main: $1"; return 1; }; }
bad=0
for r in cal car cent fla mida midw ne nw ny se sw ten tex; do
  for k in mix demand trade; do get "regions/$k/$r.json" "$k/$r.json" & done; wait
done
for f in regions/index.json grid_network.json board.json regions/trade_matrix.json; do get "$f" "$(basename "$f")" || bad=1; done
[ "$(find "$out" -name '*.json' -size +1k | wc -l)" -ge 43 ] || bad=1
echo "$sha" > "$out/commit"; echo "main at $sha, bad=$bad"; exit $bad
