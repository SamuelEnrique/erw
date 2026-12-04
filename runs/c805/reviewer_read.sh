#!/bin/bash
# Chain 805 (session 12410): this worktree's local build read as a reviewer (port 4805): the reviewer link's cookie
# taken by /r/<token> (the token read from its file, never printed), then each page's status and the words to find.
cd /c/Users/Shared/Documents/erw-w2 || exit 9
B=http://localhost:4805
J=runs/c805/rev_jar.txt
rm -f $J
curl -s -o /dev/null -c $J -b $J -L "$B/r/$(cat runs/c805/reviewer_token.txt)"
page() {  # path, then words that must be on it, then (after --not) words that must not
  local p=$1; shift
  curl -s -b $J -o runs/c805/rev_page.html -w "%{http_code}" "$B$p" > runs/c805/rev_code.txt
  local code=$(cat runs/c805/rev_code.txt) miss="" bad="" neg=0
  for w in "$@"; do
    if [ "$w" = "--not" ]; then neg=1; continue; fi
    if [ $neg = 0 ]; then grep -qF -- "$w" runs/c805/rev_page.html || miss="$miss [$w]"; else grep -qF -- "$w" runs/c805/rev_page.html && bad="$bad [$w]"; fi
  done
  echo "$code $p missing:${miss:- none} present-but-should-not:${bad:- none}"
}
page /ask "A question about ERCOT, CAISO and SPP prices" "checked against the results of the queries" "20 a day for each review link" "/data/methods/ask_answers" "curtail in November 2026" "hub average in October 2026" "generation in September 2026" --not "35 days" "What did power cost"
page /data/methods/ask_answers "How Ask answers a question" "six tools" --not "batter"
page /data/methods/ask "" --not "battery_stack_monthly"
page /about "Tables with public rows" "computed by the ERW from other tables" "A row is shown only when its publisher allows republication" "more ERW tables come from it than from any other publisher" "Datacenters" --not "uppercase tracking-wide" "every one of its sources allows republication"
page /thesis "A run from this page draws its trends from EIA" "on the warehouse machine" --not "Interconnection software" "Performance monitoring software"
page "/thesis?run=20261204T100301Z-02cf36&tab=trends" "via ERW table" --not "text-[11px]"
page "/thesis?run=20261204T100301Z-02cf36&tab=policy" "" --not ">Read</th>"
