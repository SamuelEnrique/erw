#!/usr/bin/env bash
# Chain 910: the thirteenth commit of the landing branch: the third thirty of decision questions and its mends (session
# 23023), from wip/c910-research. Run from the main copy:  bash runs/c910/land_cut_s23.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
git checkout -q "$REF" -- \
  warehouse/analysis/research/q_capacity_by_technology.py warehouse/analysis/research/q_battery_month_revenue.py \
  warehouse/analysis/research/q_ercot_as_price_year.py \
  warehouse/analysis/research/thirty_c_c910.json warehouse/analysis/research/thirty_c_c910_results.json \
  warehouse/analysis/research/thirty_c_c910_results_after.json \
  tests/test_session23023_research_third_thirty.py docs/methods/research_typed_questions.md \
  docs/state/c910/modules/third_thirty docs/state/c910/thirty_after_s23.json docs/state/c910/stored_after_mends.txt
git show "$REF:runs/c910/handcheck_third_thirty.py" > runs/c910/handcheck_third_thirty.py
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_third_thirty.py
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_s23_land.txt
