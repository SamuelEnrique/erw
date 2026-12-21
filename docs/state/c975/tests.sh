#!/bin/bash
# Chain 975: the thesis tests in four parts at the same time; each part's own exit code is read. Usage: bash docs/state/c975/tests.sh
cd "$(git rev-parse --show-toplevel)" || exit 9
unset THESIS_TABLE_OVER THESIS_STORE THESIS_FIT      # a shell that has run packets carries these; the tests set their own
export OPENBLAS_NUM_THREADS=1 PYTHONIOENCODING=utf-8
PY=C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe
mkdir -p runs/c975; N=4
mapfile -t F < <( (cat docs/state/c950/thesis_test_files.txt; ls tests/test_session3100*.py tests/test_session2800*.py 2>/dev/null) | tr -d '\r' | tr ' ' '\n' | grep -v '^$' | sort -u)
for i in $(seq 0 $((N-1))); do
  part=(); for j in "${!F[@]}"; do [ $((j % N)) -eq $i ] && part+=("${F[$j]}"); done
  "$PY" -m pytest -q --no-header -p no:cacheprovider --durations=3 "${part[@]}" > runs/c975/tests_$i.out 2>&1 & p[$i]=$!
done
bad=0
for i in $(seq 0 $((N-1))); do wait ${p[$i]}; e=$?; [ $e -ne 0 ] && bad=1; echo "part $i exit=$e: $(grep -E ' (passed|failed|error)' runs/c975/tests_$i.out | tail -1)"; done
exit $bad
