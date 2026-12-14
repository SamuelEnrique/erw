#!/usr/bin/env bash
# Chain 910: the fifth commit of the landing branch: queue_fuel_shares (session 23015) and the retail power answer's span of
# months (session 23016), from wip/c910-research. Run from the main copy:  bash runs/c910/land_cut_two_answers.sh
# It stages only; the commit is made after the tests, scv_freeze.py check and the em dash read have run on the staged tree.
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
test -z "$(git status --porcelain)" || { echo "the landing worktree is not clean: nothing done"; exit 1; }
echo "engine.py, this branch against $REF (only the list of answers may differ):"
git diff --stat HEAD "$REF" -- warehouse/analysis/research/engine.py | tail -1
git checkout -q "$REF" -- \
  warehouse/analysis/research/engine.py warehouse/analysis/research/q_queue_fuel_shares.py warehouse/analysis/research/q_queue_outcomes.py \
  warehouse/analysis/research/q_retail_power.py \
  tests/test_session23015_research_queue_fuel_shares.py tests/test_session23016_research_retail_months_back.py tests/test_session23014_research_sides.py \
  docs/methods/research_typed_questions.md \
  docs/state/c910/modules/queue_fuel_shares.md docs/state/c910/modules/queue_fuel_shares \
  docs/state/c910/modules/retail_months_back.md docs/state/c910/modules/retail_months_back \
  docs/state/c910/thirty_after_fuel_shares.json docs/state/c910/thirty_after_retail_span.json
git show "$REF:runs/c910/handcheck_fuel_shares.py" > runs/c910/handcheck_fuel_shares.py
git show "$REF:runs/c910/handcheck_b04.py" > runs/c910/handcheck_b04.py
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_fuel_shares.py runs/c910/handcheck_b04.py
git diff --cached --stat
git diff --cached --name-only > runs/c910/staged_two.txt
