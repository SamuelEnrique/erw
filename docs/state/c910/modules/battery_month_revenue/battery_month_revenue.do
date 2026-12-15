* ERW Research, battery_month_revenue: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_battery_month_revenue.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring revenue_total_usd_per_mw revenue_energy_usd_per_mw revenue_ancillary_usd_per_mw days_held days_in_month duration_hours, replace force

sort month

display "months=" _N

display "first_month=" month[1]

display "last_month=" month[_N]

summarize revenue_total_usd_per_mw

local high = r(max)

local low = r(min)

display "high_usd_per_mw=" %14.4f `high'

display "low_usd_per_mw=" %14.4f `low'

display "gap_usd_per_mw=" %14.4f `high' - `low'

display "low_below_high_pct=" %12.6f (`high' - `low') / `high' * 100

display "sum_usd_per_mw=" %14.4f r(sum)

display "mean_usd_per_mw=" %14.4f r(mean)

list month revenue_total_usd_per_mw

sort revenue_total_usd_per_mw month

display "low_month=" month[1]

gsort -revenue_total_usd_per_mw month

display "high_month=" month[1]
