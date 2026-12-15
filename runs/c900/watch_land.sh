#!/usr/bin/env bash
# Chain 900 (session 21034): watch one landing from its push to Vercel's status on the merge.
#   bash runs/c900/watch_land.sh <pushed head sha> <task branch>
# Prints one line a change: the gate run's status, its conclusion, the merge on main, Vercel's state. Exits at
# Vercel success or failure on the merge, at a failed gate, or after 120 minutes. Reads GH_TOKEN from .env.
sha="$1"; br="$2"
cd /c/Users/Shared/Documents/erw || exit 9
tok=$(grep '^GH_TOKEN=' .env | head -1 | cut -d= -f2- | tr -d '"\r')
api() { curl -s -H "Authorization: Bearer $tok" -H "Accept: application/vnd.github+json" "https://api.github.com/repos/SamuelEnrique/erw/$1"; }
last=""; end=$(( $(date +%s) + 7200 )); merge=""
while [ "$(date +%s)" -lt "$end" ]; do
  if [ -z "$merge" ]; then
    r=$(api "actions/runs?head_sha=$sha&per_page=5" | .venv/Scripts/python.exe -c "
import json,sys
d=json.load(sys.stdin)
rs=[r for r in d.get('workflow_runs',[]) if r.get('event')=='push']
print(' | '.join(f\"{r['id']} {r['name']} {r['status']} {r['conclusion']}\" for r in rs) or 'no run yet')" 2>/dev/null)
    if [ "$r" != "$last" ]; then echo "$(date -u +%H:%M:%S) gate: $r"; last="$r"; fi
    case "$r" in *"completed failure"*|*"completed cancelled"*) echo "$(date -u +%H:%M:%S) GATE FAILED"; exit 1;; esac
    git fetch -q origin main 2>/dev/null
    m=$(git log --format=%H --merges -20 origin/main | while read c; do git rev-parse "$c^2" 2>/dev/null | grep -q "^$sha" && echo "$c" && break; done)
    if [ -z "$m" ] && git merge-base --is-ancestor "$sha" origin/main 2>/dev/null; then m=$(git rev-parse origin/main); fi
    if [ -n "$m" ]; then merge="$m"; echo "$(date -u +%H:%M:%S) merged on main: $merge"; last=""; fi
  else
    s=$(api "commits/$merge/status" | .venv/Scripts/python.exe -c "
import json,sys
d=json.load(sys.stdin)
print(' | '.join(f\"{x['context']} {x['state']} {x.get('updated_at','')}\" for x in d.get('statuses',[])) or 'no status yet')" 2>/dev/null)
    if [ "$s" != "$last" ]; then echo "$(date -u +%H:%M:%S) vercel: $s"; last="$s"; fi
    case "$s" in *"success"*) echo "$(date -u +%H:%M:%S) DEPLOYED $merge"; exit 0;; *"failure"*|*"error"*) echo "$(date -u +%H:%M:%S) DEPLOY FAILED $merge"; exit 1;; esac
  fi
  sleep 30
done
echo "$(date -u +%H:%M:%S) TIMEOUT"; exit 2
