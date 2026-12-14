* ERW Research, interconnection_time: reproduces the card's numbers from its CSV

* Stata's centiles can differ from pandas' in the quartiles' last digits (another interpolation); the median is the same

clear all

import delimited "erw_2026_research_interconnection_time.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring months, replace force

display "projects=" _N

summarize months, detail

display "median_months=" %9.3f r(p50)
