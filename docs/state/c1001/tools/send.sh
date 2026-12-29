#!/usr/bin/env bash
# Chain 1001 (session 43500): a finished pass of a section page is checked for held data, committed and pushed. bash docs/state/c1001/tools/send.sh <grid|board> <pass number> <session> "<what changed>"
# Not sent unless every check of look.sh ended 0, no file holds an em dash and held_public ends 0. Exit 0 only when the push went through.
cd "$(dirname "$0")/../../../.." || exit 2
# session 43509: no repack of git's own after a commit or a push (one filled the disk on 29 December)
export GIT_CONFIG_COUNT=2 GIT_CONFIG_KEY_0=gc.auto GIT_CONFIG_VALUE_0=0 GIT_CONFIG_KEY_1=maintenance.auto GIT_CONFIG_VALUE_1=false
pg=$1; n=$2; d=runs/c1001/$pg$n; main=$(cygpath -m "$(git rev-parse --path-format=absolute --git-common-dir)/..")
[ "$(git branch --show-current)" = wip/c1001-front ] || { echo "not on the branch"; exit 2; }
for k in see check eslint tsc; do c=$(cat "$d/$k.code" 2>/dev/null); [ "$c" = 0 ] || { echo "$k=${c:-not run}: not sent"; exit 1; }; done
git checkout -- site/AGENTS.md
paths="docs/reviews/design-2026-12-24 docs/design docs/state/c1001 docs/state/progress_c1001.md site/app/design site/data/design1001"
# session 43707: with ONE=1 only the page's own files are sent, because another worker may be mending the other page in the same folder
if [ "$ONE" = 1 ]; then p2=""; for x in docs/reviews/design-2026-12-24/${pg}_passes.md docs/reviews/design-2026-12-24/stills/${pg}_p${n}_1440.jpg docs/reviews/design-2026-12-24/stills/${pg}_p${n}_390.jpg docs/state/progress_c1001.md docs/state/c1001/tools/send.sh docs/state/c1001/tools/${pg}_trials.mjs site/app/design/$pg; do [ -e "$x" ] && p2="$p2 $x"; done; paths=$p2; fi
if grep -rlI $'\xe2\x80\x94' $paths docs/reviews/review-2026-12-25-grid-board.md 2>/dev/null; then echo "em dash above: not committed"; exit 1; fi
git add $paths 2>/dev/null; [ -f docs/reviews/review-2026-12-25-grid-board.md ] && git add docs/reviews/review-2026-12-25-grid-board.md 2>/dev/null
git commit -q -m "Session $3 (chain 1001), $pg pass $n: $4

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>" 2>/dev/null; echo "commit=$?"
"$main/.venv/Scripts/python.exe" warehouse/held_public.py --tables "$main/warehouse/output" --only docs/,design1001 > "$d/held.out" 2>&1; h=$?; echo "held=$h"; tail -1 "$d/held.out"
[ "$h" = 0 ] || { echo "held data check failed: not pushed"; exit 1; }
git push -q origin HEAD:wip/c1001-front 2>/dev/null; p=$?; echo "push=$p"; git status --short | head -5; exit $p
