# Route 2: read the raw warehouse files directly (not the extracts), RES rows only.
# usage: awk -F, -f route2.awk prices.csv sales.csv
/^#/ { next }
$1 !~ /:RES$/ { next }
{
  split($1, e, ":"); st = e[3]; m = substr($3, 1, 7)
  if (e[2] == "retail_price") P[st, m] = $4
  else if (e[2] == "retail_sales") S[st, m] = $4
  else if (e[2] == "customers") C[st, m] = $4
  if (length(st) == 2) ST[st] = 1
}
END {
  # Q13: Jan-Sep weighted US price per year
  for (y = 2001; y <= 2026; y++) {
    num = 0; den = 0
    for (k = 1; k <= 9; k++) { m = sprintf("%d-%02d", y, k); num += P["US", m] * S["US", m]; den += S["US", m] }
    printf "Q13 %d %.2f\n", y, num / den
  }
  # Q1: Sep 2026 max and min among two-letter codes except US
  mx = -1; mn = 1e9
  for (st in ST) { if (st == "US") continue; v = P[st, "2026-09"] + 0; if (v > mx) { mx = v; smx = st } if (v < mn) { mn = v; smn = st } }
  printf "Q1 US %s max %s %s min %s %s\n", P["US", "2026-09"], smx, mx, smn, mn
  # windows
  n = 0
  for (k = 10; k <= 12; k++) { A[++n] = sprintf("2025-%02d", k); B[n] = sprintf("2024-%02d", k) }
  for (k = 1; k <= 9; k++) { A[++n] = sprintf("2026-%02d", k); B[n] = sprintf("2025-%02d", k) }
  # Q14: revenue over customers
  for (w = 1; w <= 2; w++) {
    rev = 0; cs = 0
    for (i = 1; i <= 12; i++) { m = (w == 1 ? A[i] : B[i]); rev += P["US", m] * S["US", m]; cs += C["US", m] }
    printf "Q14 %s revenue %.0f meancust %.0f bill %.2f\n", (w == 1 ? "new" : "before"), rev, cs / 12, rev / (cs / 12) / 12
  }
  # Q15: every state's change
  for (st in ST) {
    na = 0; da = 0; nb = 0; db = 0; miss = 0
    for (i = 1; i <= 12; i++) {
      if (!((st, A[i]) in S) || !((st, A[i]) in P) || !((st, B[i]) in S) || !((st, B[i]) in P)) miss++
      na += P[st, A[i]] * S[st, A[i]]; da += S[st, A[i]]; nb += P[st, B[i]] * S[st, B[i]]; db += S[st, B[i]]
    }
    if (miss) { printf "Q15 %s missing %d\n", st, miss; continue }
    printf "Q15 %s %.3f %.3f %.3f\n", st, nb / db / 10, na / da / 10, (na / da) / (nb / db) * 100 - 100
  }
}
