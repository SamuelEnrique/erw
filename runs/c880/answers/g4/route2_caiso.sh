#!/bin/bash
# Second route for Q8 and Q23: awk on the raw rows of the CAISO fuel supply tables.
cd /c/Users/Shared/Documents/erw/warehouse/output || exit 9
F=caiso_fuel_supply.csv
H=caiso_fuel_supply_history.csv
echo "Q8 21 Dec 2025 (UTC 2025-12-21T08 to 2025-12-22T07)"
grep -v '^#' $F | awk -F, '$3>="2025-12-21T08:00:00Z" && $3<="2025-12-22T07:00:00Z" {t+=$4; n++; if($2=="solar_mw") s+=$4} END{printf "solar %.0f total %.0f share %.2f rows %d\n", s, t, s/t*100, n}'
echo "Q8 21 Jun 2025 (UTC 2025-06-21T07 to 2025-06-22T06)"
grep -v '^#' $F | awk -F, '$3>="2025-06-21T07:00:00Z" && $3<="2025-06-22T06:00:00Z" {t+=$4; n++; if($2=="solar_mw") s+=$4} END{printf "solar %.0f total %.0f share %.2f rows %d\n", s, t, s/t*100, n}'
echo "Q23: UTC hours where solar+wind+geothermal+biomass+biogas+small_hydro >= sum of all 13 columns; distinct UTC dates, Jan to Nov"
cat <(grep -v '^#' $H) <(grep -v '^#' $F) | awk -F, '$1=="caiso:ISO" {t[$3]+=$4; if($2=="solar_mw"||$2=="wind_mw"||$2=="geothermal_mw"||$2=="biomass_mw"||$2=="biogas_mw"||$2=="small_hydro_mw") r[$3]+=$4} END{for(k in t) if(r[k]>=t[k]) {y=substr(k,1,4); m=substr(k,6,2); d=substr(k,1,10); if((y=="2025"||y=="2026") && m<="11") {if(!(d in seen)){seen[d]=1; c[y]++}; h[y]++}} for(y in c) print y, "days", c[y], "hours", h[y]}'
echo "Q23 days held Jan to Nov (UTC dates with 24 solar rows)"
cat <(grep -v '^#' $H) <(grep -v '^#' $F) | awk -F, '$2=="solar_mw" {d=substr($3,1,10); n[d]++} END{for(d in n) {y=substr(d,1,4); m=substr(d,6,2); if((y=="2025"||y=="2026") && m<="11") {if(n[d]==24) full[y]++; else part[y]++}} for(y in full) print y, "full", full[y], "partial", part[y]}'
