* ERW Research, battery_fleet_years: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_battery_fleet_years.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring year battery_operating_mw, replace force

list month battery_operating_mw if kind == "latest month held"

keep if kind == "year-end"

sort year

display "year_ends=" _N

display "first_year=" year[1]

display "first_mw=" %14.4f battery_operating_mw[1]

display "last_year=" year[_N]

display "last_mw=" %14.4f battery_operating_mw[_N]

display "change_mw=" %14.4f battery_operating_mw[_N] - battery_operating_mw[1]

display "times=" %12.6f battery_operating_mw[_N] / battery_operating_mw[1]

list year battery_operating_mw
