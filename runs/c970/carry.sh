#!/bin/bash
# Chain 970: carry.sh <to branch> <from sha> <table> [...]: in the worktree erw-c970, merges the earlier landing and adds the codebook of the branch's own tables
cd "$(dirname "$0")/../../../erw-c970" || exit 9; B=$1; F=$2; shift 2
git checkout -q "$B" || exit 8; git merge -q --no-edit "$F" > /dev/null 2>&1; C=$(git diff --name-only --diff-filter=U); [ -n "$C" ] && { echo "conflicts: $C"; exit 8; }
bash ../erw/runs/c970/codebook.sh "$PWD" "$@" > ../erw/runs/c970/cb_tmp.out 2>&1; R=$?; mv ../erw/runs/c970/cb_tmp.out "../erw/runs/c970/cb_$(basename "$B").out" 2>/dev/null; [ $R -eq 0 ] || { echo "codebook $R"; exit 1; }
git add warehouse/metadata/variables docs/codebook site/data/codebook_methods.json; git diff --cached --stat | tail -1
git commit -q -m "Chain 970: the codebook of $# tables of this landing, which the full suite asks of every public table

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"; git status --short | grep -v '^??' | head -3; git log -1 --format=%h
