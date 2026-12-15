#!/usr/bin/env bash
# Chain 910 (session 23157): the test files listed in a file (words), run in batches of N files, one pytest process a batch, never piped.
#   bash runs/c910/batches.sh <list file> <label> [N, default 25]   writes runs/c910/batches_<label>_<k>.out, prints each batch's last line
cd "$(dirname "$0")/../.." || exit 2
export RESEARCH_GENERAL=off
PY=/c/Users/lossa/Documents/erw/.venv/Scripts/python.exe
N=${3:-25}
read -r -a FILES < <(tr '\n' ' ' < "$1")
worst=0
k=0
for ((i = 0; i < ${#FILES[@]}; i += N)); do
  k=$((k + 1))
  OUT=runs/c910/batches_$2_$k.out
  "$PY" -m pytest -q -p no:cacheprovider "${FILES[@]:i:N}" > "$OUT" 2>&1
  code=$?
  part=("${FILES[@]:i:N}")
  echo "batch $k (${#part[@]} files): exit=$code | $(tail -n 1 "$OUT")"
  [ "$code" -gt "$worst" ] && worst=$code
done
echo "worst exit=$worst"
exit $worst
