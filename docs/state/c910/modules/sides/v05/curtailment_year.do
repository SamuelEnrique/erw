* ERW Research, curtailment_year, side by side: reproduces each side's numbers from the one CSV

* For each side: the side's rows are kept and exported to a file of their own, then read by the answer's own commands

* sides_apart on the card is the largest less the smallest of mwh across the sides printed below

clear all

* side: SPP

import delimited "erw_2026_research_curtailment_year.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "SPP"

drop side

export delimited using "erw_2026_research_curtailment_year_spp.csv", replace

display "side: SPP"

* ERW Research, curtailment_year: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_curtailment_year_spp.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring mwh, replace force

summarize mwh if role == "year"

display "mwh=" %16.3f r(sum)

summarize mwh if role == "year_before"

display "mwh_year_before=" %16.3f r(sum)

* side: CAISO

import delimited "erw_2026_research_curtailment_year.csv", varnames(7) rowrange(8) stringcols(_all) clear

keep if side == "CAISO"

drop side

export delimited using "erw_2026_research_curtailment_year_caiso.csv", replace

display "side: CAISO"

* ERW Research, curtailment_year: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_curtailment_year_caiso.csv", varnames(1) rowrange(2) stringcols(_all) clear

destring mwh, replace force

summarize mwh if role == "year"

display "mwh=" %16.3f r(sum)

summarize mwh if role == "year_before"

display "mwh_year_before=" %16.3f r(sum)
