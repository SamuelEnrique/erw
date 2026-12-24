#!/usr/bin/env bash
# Chain 1001: the front page's two films. bash docs/state/c1001/tools/film.sh <name> [1440|390]
# Writes docs/reviews/design-2026-12-24/films/<name>-<width>.mp4; exits with the recorder's own code.
export MSYS_NO_PATHCONV=1
cd "$(dirname "$0")/../../../.." || exit 2
out=docs/reviews/design-2026-12-24/films; mkdir -p "$out"
for w in ${2:-1440 390}; do
  h=900; [ "$w" = 390 ] && h=844
  node docs/state/c985/tools/record10.mjs "$1-$w=/design/front" --w "$w" --h "$h" --internal --steps docs/state/c1001/tools/film_steps.mjs --out "$out" || exit 1
done
