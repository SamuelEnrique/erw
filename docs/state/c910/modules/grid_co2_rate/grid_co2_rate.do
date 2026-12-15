* ERW Research, grid_co2_rate: reproduces the card's numbers from its CSV

* a rate the question did not ask for has no rows: its column then prints as missing

clear all

import delimited "erw_2026_research_grid_co2_rate.csv", varnames(6) rowrange(7) stringcols(_all) clear

keep if measure == "average" | measure == "marginal"

destring hours sum, replace force

gen double s_avg = sum if measure == "average"

gen double s_mar = sum if measure == "marginal"

bysort grid measure: egen double h = total(hours)

collapse (sum) s_avg s_mar (max) h (count) n_avg = s_avg n_mar = s_mar, by(grid)

gen double kg_mwh = s_avg / h if n_avg > 0

gen double kg_mwh_marginal = s_mar / h if n_mar > 0

gen double marginal_over_average = s_mar / s_avg if n_avg > 0 & n_mar > 0

format kg_mwh kg_mwh_marginal marginal_over_average %12.4f

list grid kg_mwh kg_mwh_marginal marginal_over_average h, noobs

quietly summarize kg_mwh

display "kg_apart=" %12.4f r(max) - r(min)

display "highest_over_lowest=" %12.4f r(max) / r(min)

quietly summarize kg_mwh_marginal

display "kg_apart_marginal=" %12.4f r(max) - r(min)

display "hours=" h[1]
