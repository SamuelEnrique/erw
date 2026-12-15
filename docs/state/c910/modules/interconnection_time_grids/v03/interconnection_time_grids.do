* ERW Research, interconnection_time_grids: reproduces the card's numbers from its CSV

* Stata's default percentile rule differs from the linear rule the card uses when a quartile falls between two projects

clear all

import delimited "erw_2026_research_interconnection_time_grids.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring months, replace force

collapse (count) projects = months (median) median_months = months (p25) p25_months = months (p75) p75_months = months, by(grid)

format median_months p25_months p75_months %12.6f

list grid projects median_months p25_months p75_months, noobs

quietly summarize median_months

display "medians_apart_months=" %12.6f r(max) - r(min)
