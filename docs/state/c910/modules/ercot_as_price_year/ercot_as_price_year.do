* ERW Research, ercot_as_price_year: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_ercot_as_price_year.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring year mcpc_dam_mean hours hours_in_day, replace force

summarize year

local ya = r(min)

local yb = r(max)

summarize mcpc_dam_mean if year == `ya'

local ma = r(mean)

display "year_a=" `ya'

display "mean_a=" %12.6f `ma'

display "days_a=" r(N)

summarize mcpc_dam_mean if year == `yb'

local mb = r(mean)

display "year_b=" `yb'

display "mean_b=" %12.6f `mb'

display "days_b=" r(N)

display "change_usd=" %12.6f `mb' - `ma'

display "change_pct=" %12.6f (`mb' - `ma') / `ma' * 100

summarize hours if year == `ya'

display "hours_a=" r(sum)

summarize hours if year == `yb'

display "hours_b=" r(sum)
