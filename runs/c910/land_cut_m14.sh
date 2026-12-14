#!/usr/bin/env bash
# Chain 910: the fourth commit of the landing branch: the second twenty's m14 (the queue outcomes answer leads with the
# measure asked), from wip/c910-research. Run from the main copy:  bash runs/c910/land_cut_m14.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
git checkout -q "$REF" -- \
  warehouse/analysis/research/q_queue_outcomes.py warehouse/analysis/research/twenty_b_c910_results_after.json \
  tests/test_session23013_research_second_twenty.py docs/methods/research_typed_questions.md
git show "$REF:runs/c910/handcheck_m14.py" > runs/c910/handcheck_m14.py
git add warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_m14.py
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_m14.txt
