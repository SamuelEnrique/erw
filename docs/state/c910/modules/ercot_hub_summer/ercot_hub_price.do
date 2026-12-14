* ERW Research, ercot_hub_price: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_ercot_hub_price.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring usd_mwh, replace force

summarize usd_mwh if market == "day-ahead"

scalar da = r(mean)

display "dam_mean_usd=" %12.3f da

summarize usd_mwh if market == "real-time"

display "rtm_mean_usd=" %12.3f r(mean)

display "rtm_max_usd=" %12.3f r(max)

display "gap_usd=" %12.3f round(da, 0.001) - round(r(mean), 0.001)
