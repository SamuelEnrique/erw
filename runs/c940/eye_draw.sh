#!/usr/bin/env bash
# Chain 940 (session 26023): draw eye read N (seed 941NN) on table138, print both sides; dropped reasons from table139.
#   bash runs/c940/eye_draw.sh N [SAMPLE_EYE_OPTIONS...]   (C940-484: e.g. --fewest docs/state/c940/settled_verdicts.csv)
set -u
cd "$(dirname "$0")/../.." || exit 9
PY=/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe
export PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1
N="${1:?eye number}"; E=runs/c940/eye$N; T=runs/c940/table138
[ -e "$E" ] && { echo "$E exists"; exit 9; }
"$PY" -I runs/c940/sample_eye.py $T $E --seed 94$N "${@:2}" > $E.sample.out 2>&1 || exit 1
mv $E/kept_60.csv $E/kept_60_sample.csv && mv $E/dropped_60.csv $E/dropped_60_sample.csv || exit 1
"$PY" -I runs/c940/eye_print.py $T $E > $E/kept_print.txt 2>&1 || exit 1
"$PY" -I runs/c940/eye_dropped_print.py runs/c940/table139 $E > $E/dropped_print.txt 2>&1 || exit 1
echo "drawn $E"
