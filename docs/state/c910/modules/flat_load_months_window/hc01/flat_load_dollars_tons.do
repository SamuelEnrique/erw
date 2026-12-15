* ERW Research, flat_load_dollars_tons: reproduces the card's numbers from its CSV

* a measure the question did not ask for has no rows: its columns then print as missing

clear all

import delimited "erw_2026_research_flat_load_dollars_tons.csv", varnames(11) rowrange(12) stringcols(_all) clear

keep if measure == "price" | measure == "co2" | measure == "co2_marginal"

destring mw hours sum, replace force

* by month (session 23040): a file whose rows carry the column ranked lists each grid's highest and lowest month of each measure,

* dollars for price and tons for the two CO2 measures; a file without the column lists nothing here

* a daily window (session 23040): the columns window_start, window_end and clock name it; the hours are already the window's own

capture gen ranked = ""

preserve

keep if ranked == "yes"

gen double figure = mw * sum

replace figure = figure / 1000 if measure != "price"

gen double fewer = -figure

bysort grid measure (fewer month): gen byte top = _n == 1

bysort grid measure (figure month): gen byte low = _n == 1

format figure %15.3f

list grid measure month figure hours top low if top == 1 | low == 1, noobs

restore

gen double usd = mw * sum if measure == "price"

gen double t = mw * sum / 1000 if measure == "co2"

gen double t_marginal = mw * sum / 1000 if measure == "co2_marginal"

bysort grid measure: egen double h = total(hours)

collapse (sum) usd t t_marginal (max) h (first) mw (count) n_usd = usd n_t = t n_tm = t_marginal, by(grid)

replace usd = . if n_usd == 0

replace t = . if n_t == 0

replace t_marginal = . if n_tm == 0

gen double usd_mwh = usd / (mw * h)

gen double kg_mwh = t * 1000 / (mw * h)

gen double kg_mwh_marginal = t_marginal * 1000 / (mw * h)

gen double marginal_over_average = t_marginal / t

format usd %15.2f

format t t_marginal %15.3f

list grid usd t t_marginal usd_mwh kg_mwh kg_mwh_marginal marginal_over_average h, noobs

quietly summarize usd

display "usd_apart=" %15.2f r(max) - r(min)

quietly summarize t

display "t_apart=" %15.3f r(max) - r(min)

quietly summarize t_marginal

display "t_apart_marginal=" %15.3f r(max) - r(min)

display "hours=" h[1]
