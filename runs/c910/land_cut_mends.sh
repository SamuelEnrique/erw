#!/usr/bin/env bash
# Chain 910: the third commit of the landing branch: the mends after side by side (session 23013), from wip/c910-research.
# Run from the main copy:  bash runs/c910/land_cut_mends.sh
# It stages only; the commit is made after the tests and scv_freeze.py check have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
git checkout -q "$REF" -- \
  warehouse/analysis/research/q_capacity_by_technology.py warehouse/analysis/research/q_premium_years_count.py \
  warehouse/analysis/research/q_queue_mw.py warehouse/analysis/research/q_retail_power.py warehouse/analysis/research/q_spot_price_years.py \
  warehouse/analysis/research/twenty_b_c910.json warehouse/analysis/research/twenty_b_c910_results.json \
  warehouse/analysis/research/twenty_b_c910_results_after.json \
  tests/test_session23013_research_three_refusals.py tests/test_session23013_research_second_twenty.py \
  docs/methods/research_typed_questions.md \
  docs/state/c910/thirty_final.json docs/state/c910/twenty_c910_final.json docs/state/c910/ten_sides_c910_final.json
git show "$REF:runs/c910/results_compare.py" > runs/c910/results_compare.py
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/results_compare.py
git diff --cached --stat
