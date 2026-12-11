#!/bin/bash
# Route 2: awk on the raw rows, no pandas. Read only.
O=/c/Users/Shared/Documents/erw/warehouse/output
F=$O/eia_retail_fuel_prices.csv
echo "== regular, every row nearest 7 Dec 2019-2026 and 8 Dec 2025 (grep)"
grep -E '^eia:EMM_EPMR_PTE_NUS_DPG,retail_price,(2019-12-09|2020-12-07|2021-12-06|2022-12-05|2023-12-04|2024-12-09|2025-12-08|2026-12-07)T' $F | cut -d, -f1-5
echo "== max of early-December readings (1 to 13 Dec) per year before 2026, from awk"
awk -F, '$1=="eia:EMM_EPMR_PTE_NUS_DPG" { m=substr($3,6,2); d=substr($3,9,2)+0; y=substr($3,1,4); if (m=="12" && d>=1 && d<=13) print y, substr($3,1,10), $4 }' $F | sort -k3 -n -r | head -8
echo "== regular row count, first and last date, gaps not 7 days"
awk -F, '$1=="eia:EMM_EPMR_PTE_NUS_DPG" {print substr($3,1,10)}' $F | sort > ./regdates.txt
wc -l < ./regdates.txt; head -1 ./regdates.txt; tail -1 ./regdates.txt
"/c/Users/Shared/Documents/erw/.venv/Scripts/python.exe" -c "import sys,datetime as D;L=[D.date.fromisoformat(x.strip()) for x in open(sys.argv[1])];print([(str(a),str(b),(b-a).days) for a,b in zip(L,L[1:]) if (b-a).days!=7])" regdates.txt 2>/dev/null || echo "(gap check by python skipped)"
echo "== Q21 sums: first 49 weekly rows of 2026 and of 2025 (awk)"
for y in 2026 2025; do
  awk -F, -v y=$y '$1=="eia:EMM_EPMR_PTE_NUS_DPG" && substr($3,1,4)==y {print substr($3,1,10), $4}' $F | sort | head -49 | awk '{s+=$2; n++; last=$1} NR==1{first=$1} END {printf "%s: n=%d %s..%s sum=%.3f mean=%.4f\n", "'$y'", n, first, last, s, s/n}'
done
echo "== Q29: the rows of each episode's deepest week and four weeks before"
grep -E '^eia:EMM_EPMR_PTE_NUS_DPG,retail_price,(2005-10-10|2005-11-07|2006-08-28|2006-09-25|2008-10-06|2008-11-03|2014-12-08|2015-01-05|2020-03-09|2020-04-06|2026-11-02|2026-11-30)T' $F | cut -d, -f3,4
S=$O/eia_fuel_spot_prices.csv
echo "== Henry Hub 1-8 Dec rows 2026 and 2025"
grep -E '^eia:henry_hub,spot_price,(2026|2025)-12-0[1-8]T' $S | cut -d, -f3,4
for y in 2026 2025; do
  awk -F, -v y=$y '$1=="eia:henry_hub" && substr($3,1,4)==y && substr($3,6,5)>="12-01" && substr($3,6,5)<="12-08" {s+=$4;n++} END {printf "Dec 1-8 %s: n=%d sum=%.3f mean=%.4f\n", y, n, s, s/n}' $S
  awk -F, -v y=$y '$1=="eia:henry_hub" && substr($3,1,4)==y && substr($3,6,5)<="12-08" {s+=$4;n++} END {printf "Jan 1-Dec 8 %s: n=%d sum=%.3f mean=%.4f\n", y, n, s, s/n}' $S
done
E=$O/eia_retail_electricity_prices.csv
echo "== US residential electricity rows Sep 2025 and Sep 2026, and newest month held"
grep -E '^eia:retail_price:US:RES,retail_price,(2025-09|2026-09|2026-10)' $E | cut -d, -f1-5
awk -F, '$1=="eia:retail_price:US:RES" {print substr($3,1,10)}' $E | sort | tail -1
H=$O/eia_heating_fuel_prices_weekly.csv
echo "== New England heating oil, 2025-10-20 and 2026-10-19, and newest row of the table"
grep -E '^eia_heating_price:W_EPD2F_PRS_R1X_DPG,residential_price,(2025-10-20|2026-10-19)T' $H | cut -d, -f1-5
awk -F, 'NR>11 && $3 ~ /^20/ {print substr($3,1,10)}' $H | sort | tail -1
