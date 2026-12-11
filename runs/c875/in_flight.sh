#!/usr/bin/env bash
# Chain 875: before a docs push to main, list the repository's workflow runs in progress or queued (a window 1 gate or
# a task/ branch in flight), and Vercel's answer. Prints branch, workflow, status and start of each; the token is
# read from the main checkout's .env and never printed.
tok=$(grep -h '^GH_TOKEN=' /c/Users/Shared/Documents/erw/.env 2>/dev/null | cut -d= -f2-)
for st in in_progress queued; do
  curl -s "https://api.github.com/repos/SamuelEnrique/erw/actions/runs?status=$st&per_page=30" -H "Authorization: Bearer $tok" \
    | /c/Users/Shared/Documents/erw/.venv/Scripts/python.exe -I -c "
import json, sys
d = json.load(sys.stdin)
for r in d.get('workflow_runs', []):
    print(sys.argv[1], r['head_branch'], '|', r['name'], '|', r['created_at'])
print(sys.argv[1], 'count', d.get('total_count'))
" "$st"
done
echo "vercel=$(curl -s -o /dev/null -w '%{http_code}' https://erw-flame.vercel.app/demos)"
