#!/usr/bin/env bash
# Chain 910: the eighth commit of the landing branch: the second thirty of decision questions and its mends (session 23019),
# from wip/c910-research. Run from the main copy:  bash runs/c910/land_cut_second_thirty.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
git checkout -q "$REF" -- \
  warehouse/analysis/research/q_lng_exports.py warehouse/analysis/research/q_battery_capacity.py warehouse/analysis/research/q_capacity_by_technology.py \
  warehouse/analysis/research/q_hub_price_year.py warehouse/analysis/research/q_battery_fleet_years.py warehouse/analysis/research/q_curtailment_year.py \
  warehouse/analysis/research/q_battery_month_revenue.py warehouse/analysis/research/q_queue_outcomes.py \
  warehouse/analysis/research/thirty_b_c910.json warehouse/analysis/research/thirty_b_c910_results.json \
  warehouse/analysis/research/thirty_b_c910_results_after.json \
  tests/test_session23019_research_second_thirty.py tests/test_session23014_research_sides.py docs/methods/research_typed_questions.md \
  docs/state/c910/modules/second_thirty docs/state/c910/thirty_after_second_thirty.json docs/state/c910/stored_after_mends.txt
git show "$REF:runs/c910/handcheck_second_thirty.py" > runs/c910/handcheck_second_thirty.py
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_second_thirty.py
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_second_thirty.txt
