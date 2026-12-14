* ERW Research, premium_years: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_premium_years.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring premium_usd_mwh year, replace force

sort year

display "premium_a=" %12.4f premium_usd_mwh[1]

display "premium_b=" %12.4f premium_usd_mwh[2]

display "change_usd=" %12.4f premium_usd_mwh[2] - premium_usd_mwh[1]
