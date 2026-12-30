#!/usr/bin/env bash
# Chain 1001: one pass of the front page, looked at and checked. bash docs/state/c1001/tools/pass.sh <pass number>
#
#   pictures   runs/c1001/p<N>/ (for the readers) and docs/reviews/design-2026-12-24/stills/p<N>_1440.jpg, _390.jpg (whole page)
#   checks     the browser one after another (one page open at a time): see, touch, overlap, notes, errors. Beside it: lint, then types; the two detectors.
#   Every exit code is printed; the script's own is 1 when see, touch, overlap, notes, errors, cells, lint or types failed. A detector's finding is not a failure.
cd "$(dirname "$0")/../../../.." || exit 2
n=$1; r=runs/c1001; d=$r/p$n; mkdir -p "$d" docs/reviews/design-2026-12-24/stills
front=site/app/design/front
( cd site && NODE_OPTIONS=--max-old-space-size=1536 npx eslint app/design/front > "../$d/eslint.out" 2>&1; echo $? > "../$d/eslint.code"
  NODE_OPTIONS=--max-old-space-size=1536 npx tsc -p ../docs/state/c1001/tools/tsconfig.front.json > "../$d/tsc.out" 2>&1; echo $? > "../$d/tsc.code" ) &
( "$HOME/.claude/skills/impeccable/scripts/impeccable" detect --json "$front" > "$d/impeccable.json" 2> "$d/impeccable.err"; echo $? > "$d/impeccable.code"
  node .claude/skills/hallmark/scripts/sloplint.mjs "$(pwd -W)/$front" --scope app --json > "$d/hallmark.json" 2> "$d/hallmark.err"; echo $? > "$d/hallmark.code" ) &
node docs/state/c1001/tools/see.mjs "$d" --jpg "docs/reviews/design-2026-12-24/stills/p$n" > "$d/see.out" 2>&1; echo $? > "$d/see.code"
node docs/state/c1001/tools/touch.mjs "$d" > "$d/touch.out" 2>&1; echo $? > "$d/touch.code"
node docs/state/c1001/tools/overlap.mjs > "$d/overlap.out" 2>&1; echo $? > "$d/overlap.code"
node docs/state/c1001/tools/notes.mjs "$d/notes" > "$d/notes.out" 2>&1; echo $? > "$d/notes.code"
node docs/state/c1001/tools/errors.mjs > "$d/errors.out" 2>&1; echo $? > "$d/errors.code"
node docs/state/c1001/tools/cells.mjs > "$d/cells.out" 2>&1; echo $? > "$d/cells.code"
wait
bad=0
for k in see touch overlap notes errors cells eslint tsc impeccable hallmark; do c=$(cat "$d/$k.code"); echo "$k=$c"; case $k in impeccable|hallmark) ;; *) [ "$c" = 0 ] || bad=1;; esac; done
cat "$d/see.out"; grep -E "FAIL|errors" "$d/touch.out"
exit $bad
