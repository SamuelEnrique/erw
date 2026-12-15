#!/usr/bin/env bash
# Chain 910: the fourteenth commit of the landing branch: one year against another (session 23024), from wip/c910-research.
# Run from the main copy:  bash runs/c910/land_cut_s24.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
echo "engine.py, this branch against $REF (only the year sides may differ):"
git diff --stat HEAD "$REF" -- warehouse/analysis/research/engine.py | tail -1
git checkout -q "$REF" -- \
  warehouse/analysis/research/engine.py warehouse/analysis/research/q_ercot_hub_price.py warehouse/analysis/research/q_spp_hub_year.py \
  warehouse/analysis/research/q_hub_price_year.py warehouse/analysis/research/q_battery_capacity.py \
  warehouse/analysis/research/q_capacity_by_technology.py warehouse/analysis/research/q_retail_power.py \
  warehouse/analysis/research/thirty_c_c910_results_after.json warehouse/analysis/research/twenty_e_c910_results_after.json \
  tests/test_session23024_research_year_sides.py docs/methods/research_typed_questions.md \
  docs/state/c910/modules/year_sides docs/state/c910/stored_after_mends.txt
git show "$REF:runs/c910/handcheck_year_sides.py" > runs/c910/handcheck_year_sides.py
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_year_sides.py
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_s24_land.txt
