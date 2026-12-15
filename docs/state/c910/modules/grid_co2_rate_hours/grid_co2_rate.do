* ERW Research, grid_co2_rate: reproduces the card's numbers from its CSV

* a rate the question did not ask for has no rows: its column then prints as missing

clear all

import delimited "erw_2026_research_grid_co2_rate.csv", varnames(6) rowrange(7) stringcols(_all) clear

* session 23041: a question asked by hour of the day. The file then holds one row for each grid and hour of the day, in a column

* hour_of_day; the block below prints those numbers and ends the do-file. A tie between two hours goes to the earlier one on the card

capture confirm variable hour_of_day

if _rc == 0 {
    keep if measure == "hour of the day"
    destring hour_of_day hours sum ranked hours_in_period days_in_period, replace force
    gen double kg_mwh_hour = round(sum / hours, 0.0001) if hours > 0
    bysort grid: egen double h = total(hours)
    bysort grid: egen double s = total(sum)
    gen double kg_mwh = s / h
    bysort grid: egen double cleanest_kg_mwh = min(kg_mwh_hour) if ranked == 1
    bysort grid: egen double dirtiest_kg_mwh = max(kg_mwh_hour) if ranked == 1
    bysort grid: egen double hours_of_day_ranked = total(ranked)
    gen double cleanest_dirtiest_kg_apart = dirtiest_kg_mwh - cleanest_kg_mwh
    gen double dirtiest_over_cleanest = dirtiest_kg_mwh / cleanest_kg_mwh if cleanest_kg_mwh > 0
    format kg_mwh_hour kg_mwh cleanest_kg_mwh dirtiest_kg_mwh cleanest_dirtiest_kg_apart dirtiest_over_cleanest %12.4f
    sort grid hour_of_day
    list grid hour_of_day hours ranked kg_mwh_hour, noobs sepby(grid)
    list grid hour_of_day cleanest_kg_mwh kg_mwh hours_of_day_ranked if ranked == 1 & kg_mwh_hour == cleanest_kg_mwh, noobs
    list grid hour_of_day dirtiest_kg_mwh cleanest_dirtiest_kg_apart dirtiest_over_cleanest if ranked == 1 & kg_mwh_hour == dirtiest_kg_mwh, noobs
    display "hours=" h[1]
    display "hours_period=" hours_in_period[1]
    display "days_period=" days_in_period[1]
    exit
}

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
