#!/usr/bin/env bash
# Chain 940, Part C (session 26019): row C925-2 done on the data machine from this chain's worktree. large_load_utility_filings
# as an INTERNAL table (warehouse/output/analysis_internal/ of the main checkout, beside chain 900's): outside coverage
# (build_coverage.py reads only warehouse/output/*.csv), the live set and every release; read by no page.
# Run through the data lock, from the worktree, with the main checkout's interpreter:
#   /c/Users/Shared/Documents/erw/.venv/Scripts/python.exe /c/Users/Shared/Documents/erw/warehouse/lock.py run \
#       --task "c940 large-load table" -- bash runs/c940/write_internal.sh runs/c940/tableN
# Steps, each a gate whose exit code is read (never piped): build into the named folder (with chain 900's PG&E table
# from the main checkout); find every row of the generic reader again in the kept text; validate with the main
# checkout's validator; only then copy the one table file, and keep its sha256 beside the copy.
set -u
cd "$(dirname "$0")/../.." || exit 9
MAIN=/c/Users/Shared/Documents/erw
PY="$MAIN/.venv/Scripts/python.exe"
export OPENBLAS_NUM_THREADS=1
T="${1:?table folder}"
OUT="$MAIN/warehouse/output/analysis_internal"
PGE="C:/Users/Shared/Documents/erw/warehouse/output/analysis_internal/pge_data_center_pipeline.csv"
"$PY" -I runs/c925/build_table.py --out "$T" --pge "$PGE" > "$T.build.out" 2>&1
r=$?; echo "build: exit=$r, $(tail -1 "$T.build.out")"; [ $r -ne 0 ] && exit 1
"$PY" -I runs/c925/verify_rows.py "$T/large_load_utility_filings.csv" > "$T.verify.out" 2>&1
r=$?; echo "found again: exit=$r, $(tail -1 "$T.verify.out")"; [ $r -ne 0 ] && exit 1
"$PY" -I "$MAIN/warehouse/validate/erw_validate.py" "$T/large_load_utility_filings.csv" > "$T.validate.out" 2>&1
r=$?; echo "validate: exit=$r"; [ $r -ne 0 ] && exit 1
mkdir -p "$OUT" && cp "$T/large_load_utility_filings.csv" "$OUT/large_load_utility_filings.csv"
r=$?; echo "written: exit=$r, $OUT/large_load_utility_filings.csv"; [ $r -ne 0 ] && exit 1
sha256sum "$OUT/large_load_utility_filings.csv" "$T/large_load_utility_filings.csv" > "$T.sha256"
r=$?; cat "$T.sha256"
exit $r
