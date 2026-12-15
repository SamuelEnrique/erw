#!/usr/bin/env bash
# Chain 925, Part C (session 24112): large_load_utility_filings, written to an INTERNAL table beside chain 900's
# (warehouse/output/analysis_internal/): outside coverage, the live set and every release; read by no page. Run on the
# data machine after runs/c925/sec_fetch.py (row C925-1) and after chain 925 has read the extract (row C925-2), from
# the main checkout with wip/c925-large-load merged, through the lock:
#   .venv/Scripts/python.exe warehouse/lock.py run --task "c925 large-load table" -- bash runs/c925/write_internal.sh
# Steps, each a gate whose exit code is read (never piped): build into runs/c925/table/; find every row of the generic
# reader again in the kept text (runs/c925/raw/); validate; only then copy the one table file under warehouse/output.
set -u
cd "$(dirname "$0")/../.." || exit 9
PY="$(pwd)/.venv/Scripts/python.exe"
OUT=warehouse/output/analysis_internal
T=runs/c925/table
"$PY" -I runs/c925/build_table.py --out "$T" > runs/c925/build_table.out 2>&1
r=$?; echo "build: exit=$r, $(tail -1 runs/c925/build_table.out)"; [ $r -ne 0 ] && exit 1
"$PY" -I runs/c925/verify_rows.py "$T/large_load_utility_filings.csv" > runs/c925/verify_rows.out 2>&1
r=$?; echo "found again: exit=$r, $(tail -1 runs/c925/verify_rows.out)"; [ $r -ne 0 ] && exit 1
"$PY" -I warehouse/validate/erw_validate.py "$T/large_load_utility_filings.csv" > runs/c925/validate.out 2>&1
r=$?; echo "validate: exit=$r"; [ $r -ne 0 ] && exit 1
mkdir -p "$OUT" && cp "$T/large_load_utility_filings.csv" "$OUT/large_load_utility_filings.csv"
r=$?; echo "written: exit=$r, $OUT/large_load_utility_filings.csv"
exit $r
