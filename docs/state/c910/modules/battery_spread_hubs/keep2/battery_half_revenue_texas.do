* ERW Research, battery_half_revenue_texas: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_battery_half_revenue_texas.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring rank price_usd_mwh revenue_usd, replace force

sort rank

egen double total = total(revenue_usd)

gen double run = sum(revenue_usd)

count if run < total / 2

local half = r(N) + 1

display "discharge_hours=" _N

display "revenue_total_usd=" %12.2f total[1]

display "half_hours=" `half'

quietly summarize price_usd_mwh if rank <= `half'

display "half_threshold_price=" %9.2f r(min)

quietly summarize price_usd_mwh

display "top_price=" %9.2f r(max)
