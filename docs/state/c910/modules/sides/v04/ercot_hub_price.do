* ERW Research, ercot_hub_price, side by side: reproduces each side's numbers from the one CSV

* For each side: the side's rows are kept and exported to a file of their own, then read by the answer's own commands

* sides_apart on the card is the largest less the smallest of rtm_hours_mean_negative across the sides printed below

clear all

* side: West

import delimited "erw_2026_research_ercot_hub_price.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "West"

drop side

export delimited using "erw_2026_research_ercot_hub_price_west.csv", replace

display "side: West"

* ERW Research, ercot_hub_price: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_ercot_hub_price_west.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring usd_mwh, replace force

summarize usd_mwh if market == "day-ahead"

scalar da = r(mean)

display "dam_mean_usd=" %12.3f da

summarize usd_mwh if market == "real-time"

display "rtm_mean_usd=" %12.3f r(mean)

display "rtm_max_usd=" %12.3f r(max)

display "gap_usd=" %12.3f round(da, 0.001) - round(r(mean), 0.001)

* side: North

import delimited "erw_2026_research_ercot_hub_price.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "North"

drop side

export delimited using "erw_2026_research_ercot_hub_price_north.csv", replace

display "side: North"

* ERW Research, ercot_hub_price: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_ercot_hub_price_north.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring usd_mwh, replace force

summarize usd_mwh if market == "day-ahead"

scalar da = r(mean)

display "dam_mean_usd=" %12.3f da

summarize usd_mwh if market == "real-time"

display "rtm_mean_usd=" %12.3f r(mean)

display "rtm_max_usd=" %12.3f r(max)

display "gap_usd=" %12.3f round(da, 0.001) - round(r(mean), 0.001)
