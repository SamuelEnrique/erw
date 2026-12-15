* ERW Research, battery_spread_hubs: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_battery_spread_hubs.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring days sum_daily_gap_usd_mwh widest_day_gap_usd_mwh, replace force

collapse (sum) s = sum_daily_gap_usd_mwh days (max) widest = widest_day_gap_usd_mwh, by(hub)

gen double gap = s / days

sort gap

format gap %12.4f

list hub gap days widest, noobs

display "days=" days[1]

display "narrowest_hub=" hub[1]

display "narrowest_gap_usd_mwh=" %12.4f gap[1]

display "widest_hub=" hub[_N]

display "widest_gap_usd_mwh=" %12.4f gap[_N]

display "hubs_apart_usd_mwh=" %12.4f gap[_N] - gap[1]

display "widest_hub_widest_day_gap_usd_mwh=" %12.4f widest[_N]
