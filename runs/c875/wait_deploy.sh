#!/usr/bin/env bash
# Chain 875: wait until a commit's combined status on GitHub reads success (the Vercel deploy), at most 12 minutes,
# asking every 40 seconds. Usage: wait_deploy.sh SHA. Prints the state each time; exit 0 at success, 1 otherwise.
sha="$1"
tok=$(grep -h '^GH_TOKEN=' /c/Users/Shared/Documents/erw/.env 2>/dev/null | cut -d= -f2-)
for i in $(seq 1 18); do
  state=$(curl -s "https://api.github.com/repos/SamuelEnrique/erw/commits/$sha/status" -H "Authorization: Bearer $tok" \
          | grep -m1 '"state"' | sed -E 's/.*"state": *"([a-z]+)".*/\1/')
  echo "$(date -u +%H:%M:%S) state=$state"
  if [ "$state" = "success" ]; then exit 0; fi
  if [ "$state" = "failure" ] || [ "$state" = "error" ]; then exit 1; fi
  sleep 40
done
exit 1
