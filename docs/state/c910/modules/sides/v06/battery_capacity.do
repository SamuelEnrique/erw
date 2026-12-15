* ERW Research, battery_capacity, side by side: reproduces each side's numbers from the one CSV

* For each side: the side's rows are kept and exported to a file of their own, then read by the answer's own commands

* sides_apart on the card is the largest less the smallest of nameplate_mw across the sides printed below

clear all

* side: Texas

import delimited "erw_2026_research_battery_capacity.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "Texas"

drop side

export delimited using "erw_2026_research_battery_capacity_texas.csv", replace

display "side: Texas"

* ERW Research, battery_capacity: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_battery_capacity_texas.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring nameplate_mw energy_mwh, replace force

display "generators=" _N

egen mw = total(nameplate_mw)

egen mwh = total(energy_mwh)

display "nameplate_mw=" %14.3f mw[1]

display "energy_mwh=" %14.3f mwh[1]

* side: California

import delimited "erw_2026_research_battery_capacity.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "California"

drop side

export delimited using "erw_2026_research_battery_capacity_california.csv", replace

display "side: California"

* ERW Research, battery_capacity: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_battery_capacity_california.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring nameplate_mw energy_mwh, replace force

display "generators=" _N

egen mw = total(nameplate_mw)

egen mwh = total(energy_mwh)

display "nameplate_mw=" %14.3f mw[1]

display "energy_mwh=" %14.3f mwh[1]
