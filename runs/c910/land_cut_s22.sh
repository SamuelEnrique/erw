#!/usr/bin/env bash
# Chain 910: the twelfth commit of the landing branch: battery_counties (session 23022), from wip/c910-research.
# Run from the main copy:  bash runs/c910/land_cut_s22.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
echo "engine.py, this branch against $REF (only the list of answers may differ):"
git diff --stat HEAD "$REF" -- warehouse/analysis/research/engine.py | tail -1
git checkout -q "$REF" -- \
  warehouse/analysis/research/engine.py warehouse/analysis/research/q_battery_counties.py \
  warehouse/analysis/research/thirty_b_c910_results_after.json warehouse/analysis/research/twenty_e_c910_results_after.json \
  tests/test_session23022_research_battery_counties.py docs/methods/research_typed_questions.md \
  docs/state/c910/modules/battery_counties docs/state/c910/thirty_after_s22.json docs/state/c910/stored_after_mends.txt
git show "$REF:runs/c910/handcheck_battery_counties.py" > runs/c910/handcheck_battery_counties.py
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_battery_counties.py
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_s22_land.txt
