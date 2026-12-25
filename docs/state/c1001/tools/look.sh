#!/usr/bin/env bash
# Chain 1001 (session 43500): one pass of a section page, looked at and checked. bash docs/state/c1001/tools/look.sh <grid|board> <pass number>
#   pictures   runs/c1001/<page><N>/ for the readers; stills/<page>_p<N>_1440.jpg and _390.jpg (the whole page) for the log
#   checks     the browser one page at a time (see.mjs, then check.mjs); lint and types beside it. Every code printed; the script's own is 1 if any failed.
cd "$(dirname "$0")/../../../.." || exit 2
pg=$1; n=$2; d=runs/c1001/$pg$n; mkdir -p "$d"
( cd site && NODE_OPTIONS=--max-old-space-size=1280 npx eslint "app/design/$pg" > "../$d/eslint.out" 2>&1; echo $? > "../$d/eslint.code"
  node --max-old-space-size=1280 node_modules/typescript/bin/tsc -p "../docs/state/c1001/tools/tsconfig.$pg.json" > "../$d/tsc.out" 2>&1; echo $? > "../$d/tsc.code" ) &
node docs/state/c1001/tools/see.mjs "$d" --url "http://localhost:3985/design/$pg" --jpg "docs/reviews/design-2026-12-24/stills/${pg}_p$n" > "$d/see.out" 2>&1; echo $? > "$d/see.code"
node docs/state/c1001/tools/check.mjs "$pg" "$d/try" > "$d/check.out" 2>&1; echo $? > "$d/check.code"
wait; bad=0
for k in see check eslint tsc; do c=$(cat "$d/$k.code"); echo "$k=$c"; [ "$c" = 0 ] || bad=1; done
cut -c1-260 "$d/see.out"; grep -E "FAIL|faults|Error" "$d/check.out"; head -c 1500 "$d/tsc.out"; grep -E "error" "$d/eslint.out" | head -5
exit $bad
