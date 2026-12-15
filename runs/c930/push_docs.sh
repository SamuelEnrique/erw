#!/usr/bin/env bash
# Chain 930 (copied from chain 905, which copied chain 875; the landing file is window 1's, where chain 900 reads): a docs-only commit on origin/main, from the branch's own versions of the paths named, with no checkout.
# Usage: push_docs.sh MESSAGE_FILE [--landing FILE] [--rm PATH] PATH...   (paths as the branch holds them; --landing FILE is written
# as docs/state/landing_request_window1.md; --rm PATH is taken out). Prints the new commit and pushes it to main.
set -u
cd /c/Users/Shared/Documents/erw-w2 || exit 9
msg="$1"; shift
landing=""
if [ "${1:-}" = "--landing" ]; then landing="$2"; shift 2; fi
gone=""
if [ "${1:-}" = "--rm" ]; then gone="$2"; shift 2; fi
git fetch -q origin main || exit 3
export GIT_INDEX_FILE="$PWD/runs/c930/docs_index"
rm -f "$GIT_INDEX_FILE"
git read-tree origin/main || exit 4
for p in "$@"; do
  blob=$(git rev-parse "HEAD:$p") || exit 5
  git update-index --add --cacheinfo "100644,$blob,$p" || exit 6
done
if [ -n "$landing" ]; then
  blob=$(git hash-object -w "$landing") || exit 7
  git update-index --add --cacheinfo "100644,$blob,docs/state/landing_request_window1.md" || exit 7
fi
if [ -n "$gone" ]; then
  git update-index --force-remove "$gone" || exit 7
fi
tree=$(git write-tree) || exit 8
commit=$(git commit-tree "$tree" -p origin/main -F "$msg") || exit 8
unset GIT_INDEX_FILE
rm -f "$PWD/runs/c930/docs_index"
echo "commit=$commit"
git diff --name-only origin/main "$commit"
git push origin "$commit:refs/heads/main"
echo "push=$?"
