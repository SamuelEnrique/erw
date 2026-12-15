#!/usr/bin/env bash
# Chain 900, part E (session 21036): the three utilities' pipeline tables, read by code from the SEC filings already
# saved under runs/c900/ (no request), written to INTERNAL tables beside oncor_lci_queue and pge_data_center_pipeline:
# outside coverage, the live set and every release; read by no page. A write under warehouse/output needs the data
# lock, so this runs only through it, from the main checkout, after the data machine's run has released it:
#   .venv/Scripts/python.exe warehouse/lock.py run --task "c900 utility pipelines" -- bash runs/c900/sec_pipe/write_internal.sh
set -u
cd "$(dirname "$0")/../../.." || exit 9
PY="$(pwd)/.venv/Scripts/python.exe"
OUT=warehouse/output/analysis_internal
rc=0
for x in "exelon_pipeline exelon_large_load_pipeline" "fe_pipeline firstenergy_data_center_pipeline" "nwe_requests northwestern_data_center_requests"; do
  set -- $x
  "$PY" -I "runs/c900/sec_pipe/$1.py" --csv "$OUT/$2.csv" > "runs/c900/sec_pipe/$1_internal.out" 2>&1
  r=$?
  echo "$2: exit=$r, $(tail -1 "runs/c900/sec_pipe/$1_internal.out")"
  [ $r -ne 0 ] && rc=1
done
exit $rc
