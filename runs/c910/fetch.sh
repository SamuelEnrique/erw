#!/usr/bin/env bash
# Chain 910 reader: fetch public pages listed in a file, one "name url" per line,
# into runs/c910/pages/. A plain reader: no cookies, no login, no form, a generic client name.
# Usage: bash runs/c910/fetch.sh runs/c910/list_N.txt
set -u
here="$(cd "$(dirname "$0")" && pwd)"
out="$here/pages"
mkdir -p "$out"
while read -r name url; do
  [ -z "${name:-}" ] && continue
  case "$name" in \#*) continue;; esac
  code=$(curl -sS -L -m 45 -A "Mozilla/5.0 (compatible; research reader)" -o "$out/$name" -w "%{http_code} %{size_download} %{url_effective}" "$url" 2>"$out/$name.err")
  now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  sum=$(sha256sum "$out/$name" 2>/dev/null | cut -c1-12)
  echo "$now $name $code $sum" | tee -a "$here/fetch_log.txt"
  sleep 1
done < "$1"
