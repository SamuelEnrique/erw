#!/bin/bash
# Chain 970: carry.sh <from> <to>: in erw-c970, merge landing X-1 into X for each X; a conflict in the generated catalogue alone is rebuilt.
cd "$(dirname "$0")/../../../erw-c970" || exit 9
if [ -n "$(git diff --name-only --diff-filter=U)" ]; then git merge --abort; fi
for x in $(seq $1 $2); do
  git checkout -q task/c970-land-$x || exit 1
  git merge -q --no-edit task/c970-land-$((x-1)) > ../erw/runs/c970/mg.out 2>&1 && continue
  U=$(git diff --name-only --diff-filter=U); [ "$U" = package/llms.txt ] || { echo "$x stops on: $U"; exit 2; }
  git checkout -q --ours package/llms.txt && ../erw/.venv/Scripts/python.exe scripts/build_llms.py > ../erw/runs/c970/llms$x.out 2>&1 || { echo "$x: no rebuild"; exit 3; }
  grep -q '<<<<<<<' package/llms.txt && exit 4
  git add package/llms.txt; git commit -q -m "Merge landing $((x-1)) into $x: the generated catalogue rebuilt" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" || exit 5
  echo "$x rebuilt"
done
echo carried to $2
