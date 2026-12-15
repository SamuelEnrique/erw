* ERW Research, spot_price_years: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_spot_price_years.csv", varnames(6) rowrange(7) stringcols(_all) clear

destring year usd, replace force

* the plain mean of each year's trading days, and the days behind it

collapse (mean) mean_usd = usd (count) days = usd, by(year)

sort year

generate double change_usd = mean_usd - mean_usd[_n - 1]

generate double change_pct = change_usd / mean_usd[_n - 1] * 100

generate double abs_usd = abs(change_usd)

generate double abs_pct = abs(change_pct)

format mean_usd change_usd change_pct %12.6f

list year mean_usd days change_usd change_pct, noobs

summarize abs_usd

list year change_usd change_pct if abs_usd == r(max), noobs

summarize abs_pct

list year change_usd change_pct if abs_pct == r(max), noobs

summarize mean_usd

display "highest_usd=" %12.6f r(max)

display "lowest_usd=" %12.6f r(min)
