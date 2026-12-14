#!/usr/bin/env bash
# Chain 910: the five twenties of chain 840 that have a results file, asked again on this branch with no model, one
# set at a time in the foreground (the script that did this in one background process was stopped for low memory).
# Run from the research worktree:  bash runs/c910/earlier_twenties.sh
# A number can differ from the recorded one: these tables are newer. What must hold is the outcome and the answer.
export RESEARCH_GENERAL=off
PY=/c/Users/lossa/Documents/erw/.venv/Scripts/python.exe
R=warehouse/analysis/research
for q in twenty_c840 twenty_c840b twenty_c840c twenty_c840d twenty_c840e; do
  "$PY" $R/run_twenty.py --questions $R/$q.json --out docs/state/c910/${q}_today.json --site "" --in-dir "C:/Users/lossa/Documents/erw/runs/c910/in" > runs/c910/${q}_today_run.out 2>&1
  echo "== $q exit=$?"
  "$PY" runs/c910/results_compare.py $R/${q}_results.json docs/state/c910/${q}_today.json
done
