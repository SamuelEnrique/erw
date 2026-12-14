* ERW Research, battery_counties: reproduces the card's ranking of counties from its CSV

clear all

import delimited "erw_2026_research_battery_counties.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring nameplate_mw, replace force

egen state_mw = total(nameplate_mw)

display "state_mw=" %14.3f state_mw[1]

display "state_generators=" _N

drop if county == ""

gen generators = 1

collapse (sum) nameplate_mw generators (first) state_mw, by(county)

gen share_pct = nameplate_mw / state_mw * 100

gsort -nameplate_mw county

gen rank = _n

display "counties=" _N

format nameplate_mw %14.3f

list rank county nameplate_mw generators share_pct if rank <= 5, noobs
