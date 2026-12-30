#!/usr/bin/env bash
# Chain 1001: the lead as it prints in a week whose earlier years the warehouse does not hold (the weeks to 26 December 2026 and 2 January 2027). Hides them from the page, takes the pictures, puts the file back.
#   bash docs/state/c1001/tools/fallback.sh <out folder> <a year to hide, or all>
set -u
f=site/data/design1001/yardstick.json; keep=runs/c1001/yardstick.keep.json
cp "$f" "$keep" || exit 1
trap 'cp "$keep" "$f"' EXIT
node -e "const fs=require('fs'),y=JSON.parse(fs.readFileSync('$f','utf8'));if('$2'==='all')y.same_week={};else delete y.same_week['$2'];fs.writeFileSync('$f',JSON.stringify(y))" || exit 1
sleep 3; timeout 150 node docs/state/c1001/tools/see.mjs "$1" --w 1440,1280,390 > "$1.out" 2>&1; echo "see=$?"
