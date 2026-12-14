* ERW Research, queue_mw, side by side: reproduces each side's numbers from the one CSV

* For each side: the side's rows are kept and exported to a file of their own, then read by the answer's own commands

* sides_apart on the card is the largest less the smallest of mw across the sides printed below

clear all

* side: battery storage

import delimited "erw_2026_research_queue_mw.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "battery storage"

drop side

export delimited using "erw_2026_research_queue_mw_battery_storage.csv", replace

display "side: battery storage"

* ERW Research, queue_mw: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_queue_mw_battery_storage.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring mw hybrid, replace force

display "projects=" _N

egen t = total(mw)

display "mw=" %14.3f t[1]

* side: solar

import delimited "erw_2026_research_queue_mw.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "solar"

drop side

export delimited using "erw_2026_research_queue_mw_solar.csv", replace

display "side: solar"

* ERW Research, queue_mw: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_queue_mw_solar.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring mw hybrid, replace force

display "projects=" _N

egen t = total(mw)

display "mw=" %14.3f t[1]

* side: gas

import delimited "erw_2026_research_queue_mw.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "gas"

drop side

export delimited using "erw_2026_research_queue_mw_gas.csv", replace

display "side: gas"

* ERW Research, queue_mw: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_queue_mw_gas.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring mw hybrid, replace force

display "projects=" _N

egen t = total(mw)

display "mw=" %14.3f t[1]
