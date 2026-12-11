#!/bin/bash
# Route 2 by awk on the raw table rows (no pandas).
O=/c/Users/Shared/Documents/erw/warehouse/output
G=/c/Users/Shared/Documents/erw-w3/runs/c880/answers/g1
BA=$O/eia930_ba_demand_hourly.csv
echo "== Q16 peak hours, sum of every BA demand_mw row at the hour (count of BAs)"
awk -F, '$2=="demand_mw" && ($3=="2025-07-29T21:00:00Z" || $3=="2026-07-02T21:00:00Z" || $3=="2024-07-15T21:00:00Z" || $3=="2026-08-10T21:00:00Z") {s[$3]+=$4; n[$3]++} END{for(k in s) printf "%s %d MW from %d BAs\n", k, s[k], n[k]}' $BA | sort
echo "== Q32 hours: sum of BA rows over the 21 hours, divided by 21"
for y in 2019 2021 2024; do
  awk -F, -v y=$y 'FNR==NR{h[$1]=1; next} $2=="demand_mw" && ($3 in h){s+=$4; n++; seen[$3]=1} END{c=0; for(k in seen)c++; printf "%s mean %.0f MW (hours %d, rows %d)\n", y, s/c, c, n}' $G/q32_hours_$y.txt $BA
done
echo "== Q32 2026 from eia930_all_demand US48 rows"
awk -F, 'FNR==NR{h[$1]=1; next} $1=="eia930:US48" && $2=="demand_mw" && ($3 in h){s+=$4; n++} END{printf "2026 mean %.0f MW (hours %d)\n", s/n, n}' $G/q32_hours_2026.txt $O/eia930_all_demand.csv
echo "== Q4 2025-26 New Year night, BA rows summed per hour"
awk -F, 'FNR==NR{h[$1]=1; next} $2=="demand_mw" && ($3 in h){s[$3]+=$4; n[$3]++} END{for(k in s) printf "%s %d MW (%d BAs)\n", k, s[k], n[k]}' $G/q4_hours_2025.txt $BA | sort
echo "== Q4 2025 two weeks before (17 Dec 20:00 ET to 18 Dec 03:00 ET = 18 Dec 01Z to 08Z)"
awk -F, '$2=="demand_mw" && $3>="2025-12-18T01:00:00Z" && $3<="2025-12-18T08:00:00Z" {s[$3]+=$4; n[$3]++} END{for(k in s) printf "%s %d MW (%d BAs)\n", k, s[k], n[k]}' $BA | sort
echo "== Q17 US48 daily rows summed by awk"
for y in 2025 2026; do
  awk -F, -v y=$y '$1=="eia930:US48" && $2=="demand_mwh" && substr($3,1,4)==y && substr($3,6,5)<="12-10" {s+=$4; n++} END{printf "%s 1 Jan-10 Dec: %.0f MWh over %d days\n", y, s, n}' $O/eia930_daily_demand.csv
  awk -F, -v y=$y '$1=="eia930:US48" && $2=="demand_mwh" && substr($3,1,4)==y && substr($3,6,2)<="09" {s+=$4; n++} END{printf "%s Jan-Sep: %.0f MWh over %d days\n", y, s, n}' $O/eia930_daily_demand.csv
done
echo "== Q2, Q3, Q10 spot rows"
grep -E "^eia930:US48,demand_mwh,(2025-12-25|2024-12-25|2023-12-25|2022-12-25|2026-01-01|2025-01-01|2025-04-20|2024-03-31)" $O/eia930_daily_demand.csv | cut -d, -f3,4
