#!/bin/bash
# Chain 1002: held_public over all of docs/ and the thesis data, then the push. A find stops the push.
#   bash runs/c1002/push.sh
cd /c/Users/lossa/Documents/erw-c1002 || exit 1
[ "$(git branch --show-current)" = "wip/c1002-thesis-look" ] || { echo "wrong branch"; exit 1; }
../erw/.venv/Scripts/python.exe warehouse/held_public.py --only docs/,site/data/thesis --tables C:/Users/lossa/Documents/erw/warehouse/output > runs/c1002/held_last.out 2>&1
code=$?
tail -1 runs/c1002/held_last.out
echo "held_public exit=$code"
[ $code -eq 0 ] || exit 1
git push -q origin wip/c1002-thesis-look 2> runs/c1002/push.err || { tail -5 runs/c1002/push.err; exit 1; }
echo "pushed $(git log -1 --format='%h %s')"
