#!/usr/bin/env bash
# Energy Research Warehouse (ERW), chain 990: held_public before every push of this branch.
#   bash docs/state/c990/tools/push.sh        exit 0: checked and pushed
#
# The files are those this branch changes against origin/main. held_public.py reads only public files (site/public, site/data,
# package, exports, and the csv, json, geojson, xlsx and zip files of docs). When the branch changes none of them the check
# has nothing to read (its exit 2), and that is said; when it changes some, the check must exit 0 on them.
cd "$(dirname "$0")/../../../.." || exit 2
PY=/c/Users/lossa/Documents/erw/.venv/Scripts/python.exe
[ "$(git branch --show-current)" = "wip/c990-launch-audit" ] || { echo "not on wip/c990-launch-audit"; exit 2; }
public=$(git diff --name-only origin/main...HEAD | grep -E '^(site/(public|data)|package|exports)/|^docs/.*\.(csv|json|geojson|xlsx|zip)$')
if [ -z "$public" ]; then
  echo "held_public: this branch changes no public file ($(git diff --name-only origin/main...HEAD | wc -l) files, none of a kind it reads)"
else
  "$PY" warehouse/held_public.py --tables C:/Users/lossa/Documents/erw/warehouse/output --only "$(echo "$public" | paste -sd,)" > runs/c990/held.out 2>&1
  code=$?
  tail -3 runs/c990/held.out | cut -c1-300
  [ $code = 0 ] || { echo "held_public exit=$code: not pushed"; exit 1; }
fi
git push -q origin wip/c990-launch-audit
code=$?
echo "push exit=$code at $(date -u +%H:%M) UTC, $(git log -1 --format=%h)"
exit $code
