* ERW Research, premium_batteries_texas: reproduces the card's numbers from its CSV

clear all

import delimited "erw_2026_research_premium_batteries_texas.csv", varnames(7) rowrange(8) stringcols(_all) clear

destring year partial premium_usd_mwh battery_mw, replace force

keep if partial == 0

sort year

display "last_full_year=" year[_N]

display "premium_last=" %9.4f premium_usd_mwh[_N]

display "battery_last=" %9.1f battery_mw[_N]

gen long order = _n

quietly summarize order if battery_mw >= 100

local f = r(min)

display "first_fleet_year=" year[`f']

display "premium_first_fleet=" %9.4f premium_usd_mwh[`f']

display "change_from_first_fleet=" %9.4f premium_usd_mwh[_N] - premium_usd_mwh[`f']

egen double top = max(premium_usd_mwh)

quietly summarize year if premium_usd_mwh == top

display "premium_peak_year=" r(min)
