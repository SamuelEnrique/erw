* ERW Research, flat_load_dollars_tons: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_flat_load_dollars_tons.csv", varnames(11) rowrange(12) stringcols(_all) clear

keep if measure == "price" | measure == "co2"

destring mw hours sum, replace force

gen double usd = mw * sum if measure == "price"

gen double t = mw * sum / 1000 if measure == "co2"

gen double h = hours if measure == "price"

collapse (sum) usd t h (first) mw, by(grid)

gen double usd_mwh = usd / (mw * h)

gen double kg_mwh = t * 1000 / (mw * h)

format usd %15.2f

format t %15.3f

list grid usd t usd_mwh kg_mwh h, noobs

quietly summarize usd

display "usd_apart=" %15.2f r(max) - r(min)

quietly summarize t

display "t_apart=" %15.3f r(max) - r(min)

display "hours=" h[1]
