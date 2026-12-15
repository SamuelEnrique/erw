#!/usr/bin/env bash
# Chain 910: the ninth commit of the landing branch: two of the second thirty that no answer took (session 23020), from
# wip/c910-research. Run from the main copy:  bash runs/c910/land_cut_s20.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
git checkout -q "$REF" -- \
  warehouse/analysis/research/q_capacity_by_technology.py warehouse/analysis/research/q_ercot_hub_price.py \
  warehouse/analysis/research/thirty_b_c910_results_after.json \
  tests/test_session23020_research_capacity_began.py tests/test_session23014_research_sides.py docs/methods/research_typed_questions.md \
  docs/state/c910/modules/capacity_began docs/state/c910/modules/ercot_highest docs/state/c910/thirty_after_s20.json docs/state/c910/stored_after_mends.txt
git show "$REF:runs/c910/handcheck_capacity_began.py" > runs/c910/handcheck_capacity_began.py
git show "$REF:runs/c910/handcheck_ercot_highest.py" > runs/c910/handcheck_ercot_highest.py
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_capacity_began.py runs/c910/handcheck_ercot_highest.py
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_s20_land.txt
