#!/usr/bin/env bash
# Chain 1001: a finished pass is filmed, checked for held data, committed and pushed. bash docs/state/c1001/tools/ship.sh <pass number> "<what changed>"
# The film (1440) and the held-data check run beside each other. Nothing is pushed unless the check ends 0; nothing is committed if a file
# holds an em dash. Exit 0 only when the push went through.
cd "$(dirname "$0")/../../../.." || exit 2
n=$1; r=runs/c1001; main=$(cygpath -m "$(git rev-parse --path-format=absolute --git-common-dir)/..")
[ "$(git branch --show-current)" = wip/c1001-front ] || { echo "not on the branch"; exit 2; }
for k in see touch overlap notes errors cells eslint tsc; do c=$(cat "$r/p$n/$k.code" 2>/dev/null); [ "$c" = 0 ] || { echo "$k=${c:-not run}: not shipped"; exit 1; }; done   # since pass 32 went out with a note check that had failed
"$main/.venv/Scripts/python.exe" warehouse/held_public.py --tables "$main/warehouse/output" --only docs/,design1001 > "$r/held.out" 2>&1 & held=$!
bash docs/state/c1001/tools/film.sh "p$n" 1440 > "$r/film.out" 2>&1; echo "film=$?"
wait $held; h=$?; echo "held=$h"; tail -1 "$r/held.out"
git checkout -- site/AGENTS.md
paths="docs/reviews/design-2026-12-24 docs/design docs/state/c1001 docs/state/progress_c1001.md site/app/design/front site/data/design1001"
if grep -rlI $'\xe2\x80\x94' $paths docs/reviews/review-2026-12-24-front.md 2>/dev/null; then echo "em dash above: not committed"; exit 1; fi
git add $paths 2>/dev/null
git commit -q -m "Chain 1001 C pass $n: $2

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" 2>/dev/null; echo "commit=$?"
[ "$h" = 0 ] || { echo "held data check failed: not pushed"; exit 1; }
git push -q origin HEAD:wip/c1001-front 2>/dev/null; p=$?; echo "push=$p"; git status --short | head -5; exit $p
