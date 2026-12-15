* ERW Research, spp_hub_year, side by side: reproduces each side's numbers from the one CSV

* For each side: the side's rows are kept and exported to a file of their own, then read by the answer's own commands

* sides_apart on the card is the largest less the smallest of mean_usd across the sides printed below

clear all

* side: South

import delimited "erw_2026_research_spp_hub_year.csv", varnames(8) rowrange(9) stringcols(_all) clear

keep if side == "South"

drop side

export delimited using "erw_2026_research_spp_hub_year_south.csv", replace

display "side: South"

* ERW Research, spp_hub_year: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_spp_hub_year_south.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring usd_per_mwh, replace force

summarize usd_per_mwh

display "hours=" r(N)

display "mean_usd=" %12.4f r(mean)

display "max_usd=" %12.4f r(max)

display "min_usd=" %12.4f r(min)

count if usd_per_mwh < 0

display "negative_hours=" r(N)

* side: North

import delimited "erw_2026_research_spp_hub_year.csv", varnames(8) rowrange(9) stringcols(_all) clear

keep if side == "North"

drop side

export delimited using "erw_2026_research_spp_hub_year_north.csv", replace

display "side: North"

* ERW Research, spp_hub_year: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_spp_hub_year_north.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring usd_per_mwh, replace force

summarize usd_per_mwh

display "hours=" r(N)

display "mean_usd=" %12.4f r(mean)

display "max_usd=" %12.4f r(max)

display "min_usd=" %12.4f r(min)

count if usd_per_mwh < 0

display "negative_hours=" r(N)
