* ERW Research, interconnection_time_states: reproduces the card's ranking of places from its CSV

* The list is the longest median first, whatever the card's order: the CSV's column named order says which the card used, and its column asked the places named

* Stata's default percentile rule differs from the linear rule the card uses when a quartile falls between two projects; the median is the same

clear all

import delimited "erw_2026_research_interconnection_time_states.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring months mw top_n floor, replace force

display "projects=" _N

quietly summarize months, detail

display "all_median_months=" %12.6f r(p50)

count if place == ""

display "no_place_projects=" r(N)

drop if place == ""

collapse (median) median_months = months (p25) p25_months = months (p75) p75_months = months (count) projects = months (sum) mw (first) floor top_n, by(place)

display "places=" _N

keep if projects >= floor

display "places_ranked=" _N

gsort -median_months place

gen rank = _n

format median_months p25_months p75_months %12.6f

format mw %14.3f

list rank place median_months projects mw p25_months p75_months, noobs
