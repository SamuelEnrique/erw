# Route 2: sum demand_mw by Eastern hour for one day straight from the raw rows of eia930_ba_demand_hourly.
# usage: grep -E '^eia930:[A-Z0-9]+,demand_mw,(D1T(0[5-9]|1|2)|D2T0[0-4])' table | awk -F, -v d1=YYYY-MM-DD -f route2.awk
# Eastern = UTC - 5 (both days are in standard time). Keeps 0 < value <= 250,000; then only authorities with 24 hours.
{
  ent = $1; ts = $3; v = $4 + 0
  if (v <= 0 || v > 250000) next
  day = substr(ts, 1, 10); hr = substr(ts, 12, 2) + 0
  e = (day == d1) ? hr - 5 : hr + 19
  if (e < 0 || e > 23) next
  key = ent SUBSEP e
  if (key in seen) next
  seen[key] = 1; val[key] = v; n[ent]++
}
END {
  for (k in val) { split(k, p, SUBSEP); if (n[p[1]] == 24) s[p[2]] += val[k] }
  full = 0; for (en in n) if (n[en] == 24) full++
  for (e = 0; e < 24; e++) printf "%d %d\n", e, s[e]
  printf "authorities %d\n", full
}
