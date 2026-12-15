#!/usr/bin/env bash
# Chain 910: the sixth commit of the landing branch: the third twenty of near neighbours and its mends (session 23017),
# from wip/c910-research. Run from the main copy:  bash runs/c910/land_cut_third_twenty.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
git checkout -q "$REF" -- \
  warehouse/analysis/research/q_queue_fuel_shares.py warehouse/analysis/research/q_queue_mw.py warehouse/analysis/research/q_flat_load_dollars_tons.py \
  warehouse/analysis/research/q_battery_spread_hubs.py warehouse/analysis/research/q_premium_years_count.py \
  warehouse/analysis/research/twenty_c_c910.json warehouse/analysis/research/twenty_c_c910_results.json \
  warehouse/analysis/research/twenty_c_c910_results_after.json \
  tests/test_session23017_research_third_twenty.py docs/methods/research_typed_questions.md \
  docs/state/c910/modules/third_twenty docs/state/c910/thirty_after_third_twenty.json
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_third.txt
