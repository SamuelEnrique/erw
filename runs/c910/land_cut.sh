#!/usr/bin/env bash
# Chain 910: cut the slim landing branch wip/c910-research-land from wip/c910-research, in the worktree ../erw-c910-land.
# Only the code, the tests, the method note, the question files and each answer's stored files (CSV, Python, do-file,
# hand check, report): not the trial cards (JSON) nor the other wordings' folders, which stay on wip/c910-research.
# Run from the main copy:  bash runs/c910/land_cut.sh <ref to take from, default wip/c910-research>
set -euo pipefail
REF="${1:-wip/c910-research}"
cd /c/Users/lossa/Documents/erw-c910-land
git checkout -q "$REF" -- \
  warehouse/analysis/research/engine.py warehouse/analysis/research/engine_places.py warehouse/analysis/research/research_common.py \
  warehouse/analysis/research/q_battery_fleet_years.py warehouse/analysis/research/q_battery_month_revenue.py \
  warehouse/analysis/research/q_battery_spread_hubs.py warehouse/analysis/research/q_caiso_curtailment_hours.py \
  warehouse/analysis/research/q_ercot_as_price_year.py warehouse/analysis/research/q_flat_load_dollars_tons.py \
  warehouse/analysis/research/q_interconnection_time_grids.py warehouse/analysis/research/q_premium_years_count.py \
  warehouse/analysis/research/q_queue_outcomes.py warehouse/analysis/research/q_spot_price.py warehouse/analysis/research/q_spot_price_years.py \
  warehouse/analysis/research/thirty_c910.json warehouse/analysis/research/thirty_c910_results.json \
  warehouse/analysis/research/twenty_c910.json warehouse/analysis/research/twenty_c910_results.json \
  warehouse/analysis/research/twenty_c910_results_after.json \
  docs/methods/research_typed_questions.md \
  tests/test_session23000_research_read_day.py tests/test_session23011_research_battery_fleet_years.py \
  tests/test_session23011_research_battery_month_revenue.py tests/test_session23011_research_ercot_as_price_year.py \
  tests/test_session23012_research_caiso_curtailment_hours.py tests/test_session23012_research_queue_outcomes.py \
  tests/test_session23012_research_spot_price_years.py tests/test_session23013_research_battery_spread_hubs.py \
  tests/test_session23013_research_flat_load_dollars_tons.py tests/test_session23013_research_interconnection_time_grids.py \
  tests/test_session23013_research_near_neighbours.py tests/test_session23013_research_premium_years_count.py \
  docs/state/c910/modules
# the hand check scripts the method note names (runs/ is ignored: they are added by force below)
mkdir -p runs/c910
for f in $(git ls-tree -r --name-only "$REF" -- runs/c910 | grep -E "handcheck_.*\.py$"); do
  git show "$REF:$f" > "$f"
done
# keep, of each answer's folder, the stored files and the hand checks; drop the cards (JSON) and the trial folders
cd docs/state/c910/modules
git rm -q -r --cached . > /dev/null
find . -name "*.json" -delete
for d in flat_load_dollars_tons/b02_first flat_load_dollars_tons/y24_first flat_load_dollars_tons/ex2 flat_load_dollars_tons/ex3 \
         flat_load_dollars_tons/r1 flat_load_dollars_tons/r2 flat_load_dollars_tons/r3 flat_load_dollars_tons/r4 flat_load_dollars_tons/r5 flat_load_dollars_tons/r6 \
         flat_load_dollars_tons/w1 flat_load_dollars_tons/w2 flat_load_dollars_tons/w3 flat_load_dollars_tons/y24 \
         battery_spread_hubs/keep1 battery_spread_hubs/keep2 battery_spread_hubs/w2 battery_spread_hubs/w3 battery_spread_hubs/r1 battery_spread_hubs/r2 \
         battery_spread_hubs/r3 battery_spread_hubs/r4 battery_spread_hubs/r5 \
         premium_years_count/w2 premium_years_count/w3 premium_years_count/since premium_years_count/ten premium_years_count/r1 premium_years_count/r2 \
         premium_years_count/r3 premium_years_count/r4 premium_years_count/r5 premium_years_count/keep1 premium_years_count/keep2 \
         interconnection_time_grids/w2 interconnection_time_grids/w3 interconnection_time_grids/y24 interconnection_time_grids/keep1 \
         interconnection_time_grids/r1 interconnection_time_grids/r2 interconnection_time_grids/r3 interconnection_time_grids/r4 interconnection_time_grids/r5 \
         interconnection_time_grids/b07 interconnection_time_grids/i04 interconnection_time_grids/i05; do
  rm -rf "$d"
done
find . -type d -empty -delete
cd /c/Users/lossa/Documents/erw-c910-land
git add docs/state/c910/modules warehouse/analysis/research docs/methods/research_typed_questions.md tests
git add -f runs/c910/handcheck_*.py
git status --short | wc -l
git diff --cached --stat | tail -1
du -sh docs/state/c910/modules | cut -f1
