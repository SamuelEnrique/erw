#!/usr/bin/env bash
# Chain 970: runs/c153/gate_held.sh (the gate and the hand checks under one hold of the build lock) with the gate's own
# scripts taken from the worktree that lands, the suite in several batches at once, and the hand checks beside each other.
# Usage: WT=<worktree> bash runs/c970/gate.sh <ref> <task> <port> <who> <outdir>     (WT holds <ref> checked out)
set -u
REF=$1; TASK=$2; PORT=$3; WHO=$4; OUT=$5
ROOT=/c/Users/Shared/Documents/erw
PY=$ROOT/.venv/Scripts/python.exe
cd "$ROOT" || exit 9
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)      # absolute: the hand checks run from another folder
say() { echo "$(date -u +%H:%M:%S) $*"; }
say "acquire $WHO"
[ "$(git -C "$WT" config --worktree core.sparseCheckout 2>/dev/null)" = true ] && { say "refused: $WT is a sparse checkout, and the gate copy would lack the same folders"; exit 8; }
$PY "$WT/scripts/buildlock.py" acquire "$WHO"; say "lock=$?"
release() { $PY "$WT/scripts/buildlock.py" release "$WHO"; say "release=$?"; }
( cd "$WT" && git fetch -q origin && git merge -q --no-edit origin/main && git push -q origin "HEAD:refs/heads/$REF" ) > "$OUT/merge.out" 2>&1
m=$?; say "merge=$m"
[ "$m" -ne 0 ] && { release; exit 8; }
# the database probe reads this one setting; a worktree has no .env, and the gate keeps every key from the suite's environment
SUPABASE_DB_URL=$(sed -n -E "s/^SUPABASE_DB_URL=[\"']?([^\"'\r]*)[\"']?\r?$/\1/p" "$ROOT/.env" | head -n 1); export SUPABASE_DB_URL
SHA=$(git -C "$WT" rev-parse HEAD); S8=${SHA:0:8}; say "sha=$SHA"
$PY "$WT/scripts/land_check.py" --ref "$SHA" --task "$TASK" --port "$PORT" --keep-worktree --lock-as "$WHO" --suite-jobs "${JOBS:-4}" > "$OUT/gate.out" 2>&1
g=$?; say "gate=$g"
if ! grep -qE "check_values \| (pass|fail)" "$OUT/gate.out"; then
  say "the gate stopped before check_values: no hand checks"; release; exit 7
fi
mkdir -p "runs/land_check/$SHA" && cp -r "$WT/runs/land_check/$SHA/." "runs/land_check/$SHA/" && cat "$WT/runs/land_check/$SHA.txt" >> "runs/land_check/$SHA.txt"
$PY runs/c147/cv_diff.py "$SHA" > "$OUT/cv_diff.out" 2>&1; cv=$?; say "cv_diff=$cv"
cd "$ROOT/../erw-land-$S8/site" || { release; exit 9; }
node node_modules/next/dist/bin/next start -p "$PORT" > "$OUT/serve.out" 2>&1 &
for i in $(seq 1 90); do
  c=$(curl -s -o /dev/null -w "%{http_code}" --max-time 20 "http://localhost:$PORT/" 2>/dev/null)
  case "$c" in 2*|3*|4*) break;; esac; sleep 2
done
say "serve answered $c after $i tries"
node scripts/warm-live.mjs "http://localhost:$PORT" > "$OUT/warm.out" 2>&1; say "warm=$?"
bad=0; pids=()
for s in check-routes check-cross-checks check-csp; do
  ( node "scripts/$s.mjs" "http://localhost:$PORT" > "$OUT/$s.out" 2>&1; r=$?; say "$s=$r"; exit $r ) & pids+=($!)
done
for p in "${pids[@]}"; do wait "$p" || bad=1; done
pid=$(netstat -ano | grep -E "[:.]$PORT .*LISTENING" | awk '{print $NF}' | head -n 1)
[ -n "$pid" ] && taskkill //PID "$pid" //T //F > /dev/null 2>&1; say "stopped $pid"
cd "$ROOT"; release
say "done sha=$SHA gate=$g cv_diff=$cv hand=$bad"
[ "$g" -eq 0 ] && [ "$cv" -eq 0 ] && [ "$bad" -eq 0 ]
