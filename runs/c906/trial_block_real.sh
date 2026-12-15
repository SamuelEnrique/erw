#!/bin/bash
# Chain 906, session 22114: the large-load run's fixed block on the real public tables, read-only from the data
# machine's own copies, with the made-up fixture load and contract (contract_mw 60). The workspace is in the session's
# scratch folder.   bash runs/c906/trial_block_real.sh SCRATCH_FOLDER
set -u
PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe
OUT=C:/Users/Shared/Documents/erw/warehouse/output
FIX=package/tests/fixtures/private
W=$1/trial_block
rm -rf "$W"; mkdir -p "$W"
export PYTHONPATH=C:/Users/Shared/Documents/erw-w2-c906/package/src OPENBLAS_NUM_THREADS=1
$PY -m erw.private init "$W/ws"; echo "init=$?"
$PY -m erw.private add $FIX/fixture_large_load.csv --label try --kind meter --tz America/Chicago --state TX --workspace "$W/ws"; echo "add meter=$?"
$PY -m erw.private add $FIX/fixture_contract_large.csv --label try --kind terms --state TX --workspace "$W/ws"; echo "add terms=$?"
for t in ercot_all_hub_prices_history carbon_intensity_hourly; do
  $PY -m erw.private pull $t --start 2026-06-01 --from-file $OUT/$t.csv --workspace "$W/ws"; echo "pull $t=$?"
done
for t in epa_avert_marginal_co2_hourly interconnection_durations_summary ercot_large_load_status; do
  $PY -m erw.private pull $t --from-file $OUT/$t.csv --workspace "$W/ws"; echo "pull $t=$?"
done
$PY -m erw.private large --label try --workspace "$W/ws" > "$W/answer_printed.txt"; echo "large=$?"
RUN=$(ls -d "$W"/ws/runs/*_large_try | tail -1)
(cd "$RUN" && $PY -I replicate.py > "$W/replicate.out"; echo "replicate=$?"; tail -1 "$W/replicate.out")
$PY runs/c906/check_block_real.py $OUT "$RUN" $FIX/fixture_large_load.csv $FIX/fixture_contract_large.csv; echo "check=$?"
$PY runs/c906/check_large_real.py $OUT "$RUN"; echo "check_rates=$?"
grep -c "fixed block" "$RUN/answer.txt"
