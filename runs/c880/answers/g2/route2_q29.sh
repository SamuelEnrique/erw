#!/bin/bash
# Route 2 for Q29: four-week change by row offset (awk), weeks at -15.6% or deeper.
# The only break in weekly rows is 1990-12-03 to 1991-01-21 (49 days): rows whose
# row-4 lies across it are skipped (1991-01-21 to 1991-02-11).
F=/c/Users/Shared/Documents/erw/warehouse/output/eia_retail_fuel_prices.csv
awk -F, '$1=="eia:EMM_EPMR_PTE_NUS_DPG" {print substr($3,1,10), $4}' $F | sort |
awk '{d[NR]=$1; v[NR]=$2}
END {
  for (i=5; i<=NR; i++) {
    if (d[i] >= "1991-01-21" && d[i] <= "1991-02-11") continue
    c = v[i]/v[i-4] - 1
    n++
    if (c <= -0.156) { printf "%s %s -> %s %.2f%%\n", d[i-4], v[i-4], v[i], 100*c; k++ }
  }
  printf "weeks compared %d, weeks at or below -15.6%%: %d\n", n, k
}'
