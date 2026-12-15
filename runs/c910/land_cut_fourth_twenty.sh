#!/usr/bin/env bash
# Chain 910: the seventh commit of the landing branch: the fourth twenty of near neighbours and its mends (session 23018),
# from wip/c910-research. Run from the main copy:  bash runs/c910/land_cut_fourth_twenty.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
echo "engine.py, this branch against $REF (only the list of conditions may differ):"
git diff --stat HEAD "$REF" -- warehouse/analysis/research/engine.py | tail -1
git checkout -q "$REF" -- \
  warehouse/analysis/research/engine.py warehouse/analysis/research/q_reserve_margin.py warehouse/analysis/research/q_capacity_by_technology.py \
  warehouse/analysis/research/q_nuclear_outage_day.py warehouse/analysis/research/q_spot_price_years.py \
  warehouse/analysis/research/q_flat_load_dollars_tons.py warehouse/analysis/research/q_grid_notices.py \
  warehouse/analysis/research/q_datacenter_construction.py warehouse/analysis/research/q_large_loads_texas.py \
  warehouse/analysis/research/q_generation_mix.py warehouse/analysis/research/q_premium_years.py \
  warehouse/analysis/research/twenty_d_c910.json warehouse/analysis/research/twenty_d_c910_results.json \
  warehouse/analysis/research/twenty_d_c910_results_after.json \
  tests/test_session23018_research_fourth_twenty.py docs/methods/research_typed_questions.md \
  docs/state/c910/thirty_after_fourth_twenty.json docs/state/c910/stored_after_mends.txt
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_fourth.txt
