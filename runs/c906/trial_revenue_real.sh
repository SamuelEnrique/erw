#!/bin/bash
# Chain 906, the battery revenue run on the real public tables, read-only from the data machine's own copies, with a
# made-up battery's statements (runs/c906/make_trial_statements.py). The workspace is in the session's scratch folder.
#   bash runs/c906/trial_revenue_real.sh SCRATCH_FOLDER
set -u
PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe
OUT=C:/Users/Shared/Documents/erw/warehouse/output
W=$1/trial_rev
rm -rf "$W"; mkdir -p "$W"
export PYTHONPATH=C:/Users/Shared/Documents/erw-w2-c906/package/src OPENBLAS_NUM_THREADS=1
$PY runs/c906/make_trial_statements.py "$W/statements.csv" || exit 3
$PY -m erw.private init "$W/ws"; echo "init=$?"
$PY -m erw.private add "$W/statements.csv" --label bess1 --kind statements --tz America/Chicago --state TX --workspace "$W/ws"; echo "add=$?"
for t in ercot_rtm_node_prices ercot_as_prices carbon_intensity_hourly; do
  $PY -m erw.private pull $t --start 2026-10-01 --end 2026-10-05 --from-file $OUT/$t.csv --workspace "$W/ws"; echo "pull $t=$?"
done
$PY -m erw.private pull epa_avert_marginal_co2_hourly --from-file $OUT/epa_avert_marginal_co2_hourly.csv --workspace "$W/ws"; echo "pull avert=$?"
$PY -m erw.private revenue --label bess1 --node ADL_RN --workspace "$W/ws" > "$W/answer_printed.txt"; echo "revenue=$?"
RUN=$(ls -d "$W"/ws/runs/*_revenue_bess1 | tail -1)
(cd "$RUN" && $PY -I replicate.py > "$W/replicate.out"; echo "replicate=$?"; tail -1 "$W/replicate.out")
$PY runs/c906/check_revenue_real.py $OUT "$RUN"; echo "check=$?"
