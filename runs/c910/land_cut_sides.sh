#!/usr/bin/env bash
# Chain 910: the second commit of the landing branch: side by side (session 23014), from wip/c910-research.
# Run from the main copy:  bash runs/c910/land_cut_sides.sh
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
git checkout -q "$REF" -- \
  warehouse/analysis/research/engine.py warehouse/analysis/research/q_battery_capacity.py warehouse/analysis/research/q_curtailment_year.py \
  warehouse/analysis/research/q_ercot_hub_price.py warehouse/analysis/research/q_queue_mw.py warehouse/analysis/research/q_retail_power.py \
  warehouse/analysis/research/q_spp_hub_year.py warehouse/analysis/research/ten_sides_c910.json warehouse/analysis/research/ten_sides_c910_results.json \
  tests/test_session23014_research_sides.py docs/methods/research_typed_questions.md \
  docs/state/c910/modules/sides.md docs/state/c910/modules/sides docs/state/c910/thirty_after_sides.json
for f in $(git ls-tree -r --name-only "$REF" -- runs/c910 | grep -E "handcheck_sides_.*\.py$"); do
  git show "$REF:$f" > "$f"
done
cd docs/state/c910/modules/sides
git rm -q -r --cached . > /dev/null
find . -name "*_card.json" -delete
find . -name "*.json" -size +200k -delete
cd /c/Users/lossa/Documents/erw-c910-land
git add docs/state/c910 warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_sides_*.py
git diff --cached --stat | tail -1
du -sh docs/state/c910/modules/sides | cut -f1
