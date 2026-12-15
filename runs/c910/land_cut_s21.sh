#!/usr/bin/env bash
# Chain 910: the eleventh commit of the landing branch: the fifth twenty of near neighbours and its mends (session 23021),
# from wip/c910-research. Run from the main copy:  bash runs/c910/land_cut_s21.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
git checkout -q "$REF" -- \
  warehouse/analysis/research/q_ercot_hub_price.py warehouse/analysis/research/q_battery_month_revenue.py \
  warehouse/analysis/research/q_interconnection_time.py warehouse/analysis/research/q_queue_outcomes.py \
  warehouse/analysis/research/twenty_e_c910.json warehouse/analysis/research/twenty_e_c910_results.json \
  warehouse/analysis/research/twenty_e_c910_results_after.json warehouse/analysis/research/thirty_b_c910_results_after.json \
  tests/test_session23021_research_fifth_twenty.py docs/methods/research_typed_questions.md \
  docs/state/c910/modules/fifth_twenty docs/state/c910/thirty_after_s21.json docs/state/c910/stored_after_mends.txt
git show "$REF:runs/c910/handcheck_fifth_twenty.py" > runs/c910/handcheck_fifth_twenty.py
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_fifth_twenty.py
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_s21_land.txt
