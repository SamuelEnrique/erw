#!/bin/sh
# Session 11419 (chain 770, part E, gate 4): rows 150 to 160 of docs/state/landing_request_oldlaptop.md against main,
# and every wip/ready-* branch trial-merged onto main (git merge-tree), at gate 3's commit and at gate 4's.
# Run from the repository root after git fetch: sh docs/reviews/changed-since-audit-2026-11-28/gate4/rows_and_ready.sh
G3=e3dad43b7
MAIN=origin/main
echo "main: $(git rev-parse --short $MAIN)"
echo "== rows 150 to 160: head an ancestor of main; each file the branch changed equal on main"
grep -E "^\| 1(5[0-9]|60) \|" docs/state/landing_request_oldlaptop.md | awk -F'|' '{print $2,$3,$4}' | tr -d '`' |
while read n b h; do
  if git merge-base --is-ancestor "$h" $MAIN; then a=yes; else a=no; fi
  mb=$(git merge-base $MAIN "$h"); same=0; all=0
  for f in $(git diff --name-only "$mb" "$h"); do
    all=$((all+1)); git diff --quiet $MAIN "$h" -- "$f" && same=$((same+1))
  done
  echo "row $n $b $h ancestor=$a files_equal_on_main=$same/$all remote=$(git rev-parse --short origin/$b)"
done
echo "== wip/ready-* trial merges (conflict at gate 3 / at main)"
n=0; c=0
for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin/wip/ready-*); do
  n=$((n+1)); a=ok; g=ok
  git merge-tree --write-tree --name-only $G3 "$b" >/dev/null 2>&1 || a=conflict
  out=$(git merge-tree --write-tree --name-only $MAIN "$b" 2>/dev/null) || g=conflict
  if [ "$a" != ok ] || [ "$g" != ok ]; then
    c=$((c+1))
    files=$(echo "$out" | sed -n '2,/^$/p' | grep -v '^$' | tr '\n' ' ')
    echo "$b gate3=$a main=$g files: $files"
  fi
done
echo "ready branches checked: $n; conflicting: $c"
