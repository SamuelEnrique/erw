#!/bin/sh
# Chain 880: put named docs/ files on origin/main as one commit on top of it,
# without a second checkout. The same files are committed on the branch first.
# usage: push_docs.sh "<message>" <path> [<path> ...]
cd /c/Users/Shared/Documents/erw-w3 || exit 9
msg="$1"; shift
for p in "$@"; do
  case "$p" in docs/*) ;; *) echo "refused: $p is not under docs/"; exit 8;; esac
  [ -f "$p" ] || { echo "missing: $p"; exit 7; }
  if grep -n "$(printf '\342\200\224')" "$p" >/dev/null; then echo "em dash in $p"; exit 6; fi
  if grep -n -E '^(<<<<<<<|=======|>>>>>>>)' "$p" >/dev/null; then echo "merge marker in $p"; exit 6; fi
done
try=0
while [ $try -lt 4 ]; do
  try=$((try+1))
  git fetch -q origin main || { echo "fetch failed"; exit 5; }
  base=$(git rev-parse origin/main)
  idx="$(pwd)/runs/c880/.docs_index"
  rm -f "$idx"
  GIT_INDEX_FILE="$idx" git read-tree "$base" || exit 4
  for p in "$@"; do
    blob=$(git hash-object -w "$p") || exit 4
    GIT_INDEX_FILE="$idx" git update-index --add --cacheinfo 100644,"$blob","$p" || exit 4
  done
  tree=$(GIT_INDEX_FILE="$idx" git write-tree) || exit 4
  rm -f "$idx"
  if [ "$tree" = "$(git rev-parse "$base^{tree}")" ]; then echo "nothing to push: main already holds these files"; exit 0; fi
  sha=$(printf '%s\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n' "$msg" | git commit-tree "$tree" -p "$base") || exit 4
  if git push -q origin "$sha:refs/heads/main"; then
    echo "pushed $sha on top of $base"
    git diff --stat "$base" "$sha" | tail -3
    exit 0
  fi
  echo "push refused (try $try), fetching again"
done
exit 3
