# Chain 880 g6, route 2: awk on the raw rows, no pandas.
# usage: awk -F, -v Q=37 -f route2.awk eia_retail_electricity_prices.csv
#        awk -F, -v Q=38 -f route2.awk eia_retail_electricity_prices.csv eia_retail_sales_monthly.csv
#        awk -F, -v Q=39 -f route2.awk eia_state_generation_monthly.csv
# Window: "new" = 2025-10..2026-09, "old" = 2024-10..2025-09, from the ts_utc text.
function win(ts,   m) {
  m = substr(ts, 1, 7)
  if (m >= "2025-10" && m <= "2026-09") return "new"
  if (m >= "2024-10" && m <= "2025-09") return "old"
  return ""
}
/^#/ { next }
$1 == "entity" { next }
{
  w = win($3); if (w == "") next
  n = split($1, e, ":")
  m = substr($3, 1, 7)
}
Q == 37 && e[2] == "retail_price" && e[4] == "RES" {
  s = e[3]; sum[s, w] += $4 / 10; cnt[s, w]++; seen[s] = 1
}
Q == 38 && e[4] == "RES" {
  s = e[3]
  if (e[2] == "retail_price") price[s, m] = $4 / 10
  if (e[2] == "retail_sales") sales[s, m] = $4
  if (e[2] == "customers") cust[s, m] = $4
  wm[m] = w; seen[s] = 1
}
Q == 39 && e[2] == "generation" {
  s = e[3]; f = e[4]; seen[s] = 1
  if (f == "ALL") { tot[s, w] += $4; nt[s, w]++ }
  if (f == "WND" || f == "SUN") { ws[s, w] += $4; nf[s, f]++ }
}
END {
  if (Q == 37) {
    for (s in seen) if (cnt[s, "new"] == 12 && cnt[s, "old"] == 12) {
      a = sum[s, "old"] / 12; b = sum[s, "new"] / 12
      printf "%s,%.4f,%.4f,%.4f\n", s, b, a, (b / a - 1) * 100
    } else printf "%s,,,,months %d %d\n", s, cnt[s, "new"], cnt[s, "old"]
  }
  if (Q == 38) {
    for (s in seen) {
      bn = bo = 0; kn = ko = 0
      for (m in wm) if ((s, m) in price && (s, m) in sales && (s, m) in cust && cust[s, m] > 0) {
        b = price[s, m] / 100 * sales[s, m] * 1000 / cust[s, m]
        if (wm[m] == "new") { bn += b; kn++ } else { bo += b; ko++ }
      }
      if (kn == 12 && ko == 12) printf "%s,%.4f,%.4f,%.4f,%.4f\n", s, bn / 12, bo / 12, (bn / bo - 1) * 100, (bn - bo) / 12
      else printf "%s,,,,,months %d %d\n", s, kn, ko
    }
  }
  if (Q == 39) {
    for (s in seen) if (nt[s, "new"] == 12 && nt[s, "old"] == 12 && (nf[s, "WND"] == 0 || nf[s, "WND"] == 24) && (nf[s, "SUN"] == 0 || nf[s, "SUN"] == 24)) {
      b = ws[s, "new"] / tot[s, "new"] * 100; a = ws[s, "old"] / tot[s, "old"] * 100
      printf "%s,%.4f,%.4f,%.4f\n", s, b, a, b - a
    } else printf "%s,,,,months ALL %d %d WND %d SUN %d\n", s, nt[s, "new"], nt[s, "old"], nf[s, "WND"], nf[s, "SUN"]
  }
}
