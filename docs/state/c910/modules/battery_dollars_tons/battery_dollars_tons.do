* ERW Research, battery_dollars_tons: reproduces the card's numbers from its CSV

* measure usd: value is the model's revenue, USD per MW; measure co2_average and co2_marginal: kg of CO2 discharged, charged and left

* t avoided = (discharged - charged + left) / 1000: positive avoided, negative added; a rate the question did not ask for prints as missing

clear all

import delimited "erw_2026_research_battery_dollars_tons.csv", varnames(15) rowrange(16) stringcols(_all) clear

destring duration_hours value days days_solved days_in_month kg_discharged_per_mw kg_charged_per_mw kg_left_per_mw mwh_charged_per_mw mwh_discharged_per_mw energy_usd_per_mw ancillary_usd_per_mw, replace force

gen double usd = value if measure == "usd"

gen double days_held = days if measure == "usd"

gen double days_in_months = days_in_month if measure == "usd"

gen double t_average = (kg_discharged_per_mw - kg_charged_per_mw + kg_left_per_mw) / 1000 if measure == "co2_average"

gen double t_marginal = (kg_discharged_per_mw - kg_charged_per_mw + kg_left_per_mw) / 1000 if measure == "co2_marginal"

gen double days_carbon = days if measure == "co2_average"

replace days_carbon = days if measure == "co2_marginal" & days_carbon == .

bysort grid month (measure): gen byte first_co2 = measure != "usd" & (_n == 1 | measure[_n - 1] == "usd")

replace days_carbon = . if first_co2 == 0

gen double solved = days_solved if first_co2 == 1

collapse (sum) usd days_held days_in_months t_average t_marginal days_carbon solved (count) n_avg = t_average n_mar = t_marginal, by(grid)

replace t_average = . if n_avg == 0

replace t_marginal = . if n_mar == 0

gen double days_out = solved - days_carbon

gen double t_marginal_less_average = t_marginal - t_average

format usd %15.4f

format t_average t_marginal t_marginal_less_average %12.4f

list grid usd days_held days_in_months t_average t_marginal t_marginal_less_average days_carbon solved days_out, noobs

quietly summarize usd

display "usd_apart_per_mw=" %15.4f r(max) - r(min)

quietly summarize t_average

display "t_apart_per_mw=" %12.4f r(max) - r(min)

quietly summarize t_marginal

display "t_apart_marginal_per_mw=" %12.4f r(max) - r(min)
