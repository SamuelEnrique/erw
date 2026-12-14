#!/usr/bin/env bash
# Chain 910 (session 23026): every question set of this chain asked again on the cut without row C910-8
# (wip/c910-research-land-no8), with no model, one set at a time in the foreground, and each compared with the
# outcome file the rows name (written on the branch that holds C910-8).
# Run from the landing worktree:  bash runs/c910/no8_ask.sh
export RESEARCH_GENERAL=off
PY=/c/Users/lossa/Documents/erw/.venv/Scripts/python.exe
R=warehouse/analysis/research
OUT=runs/c910/no8
mkdir -p "$OUT"
for pair in "thirty_c910:thirty_c910_results" "twenty_c910:twenty_c910_results_after" "twenty_b_c910:twenty_b_c910_results_after" \
            "twenty_c_c910:twenty_c_c910_results_after" "ten_sides_c910:ten_sides_c910_results" \
            "thirty_b_c910:thirty_b_c910_results_after" "thirty_c_c910:thirty_c_c910_results_after" \
            "twenty_e_c910:twenty_e_c910_results_after"; do
  q="${pair%%:*}"
  before="${pair##*:}"
  "$PY" $R/run_twenty.py --questions $R/$q.json --out $OUT/${q}_no8.json --site "" --in-dir "C:/Users/lossa/Documents/erw/runs/c910/in" > $OUT/${q}_run.out 2>&1
  echo "== $q exit=$?"
  "$PY" runs/c910/results_compare.py $R/$before.json $OUT/${q}_no8.json
done
