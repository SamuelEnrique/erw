* ERW Research, premium_years_count: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_premium_years_count.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring premium_usd_mwh year level_usd_mwh, replace force

sort year

gen byte hit = premium_usd_mwh > level_usd_mwh if way == "above"

replace hit = premium_usd_mwh < level_usd_mwh if way == "below"

replace hit = premium_usd_mwh >= level_usd_mwh if way == "at or above"

replace hit = premium_usd_mwh <= level_usd_mwh if way == "at or below"

quietly count

display "years=" r(N)

quietly count if hit == 1

display "years_counted=" r(N)

quietly summarize premium_usd_mwh

display "highest_usd_mwh=" %12.4f r(max)

display "lowest_usd_mwh=" %12.4f r(min)

display "latest_usd_mwh=" %12.4f premium_usd_mwh[_N]
