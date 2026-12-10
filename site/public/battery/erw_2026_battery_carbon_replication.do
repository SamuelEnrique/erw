* ERW, What a battery earns (/cost-of-power/battery): the CO2 row of the default case, rebuilt from erw_2026_battery_carbon.csv.

* The default case: ERCOT, a 4-hour battery, perfect foresight, round trip 86 percent, one cycle a day, 100 MW. Method: docs/methods/battery_carbon.md (chain 820, session 15001).

* For each hour: energy discharged times the grid's carbon intensity in that hour, less energy charged times the intensity of the hour it charged. Days marked day_left_out (the battery moves energy in an hour with no intensity) are left out whole. Each day, the charge still stored at its end is left out of the charge, at the day's average charging intensity. Average rate, not marginal.

* The file has 12 comment lines; the column names are on line 13 and the hours start on line 14.

* Not run: Stata is not on the machine that wrote it; its Python mirror (erw_2026_battery_carbon_replication.py) was run and printed, for November 2025 to October 2026 (built 10 December 2026):

*   days solved 364, kept 359, left out 5

*   MWh per MW still stored at the days' ends: 7.9343 (2.1842 t, left out of the charge)

*   t CO2 avoided per MW: 47.2056

*   t CO2 avoided for 100 MW: 4,721

clear all
set more off
local mw = 100

import delimited using "erw_2026_battery_carbon.csv", varnames(13) rowrange(14) stringcols(1 2 3) clear

destring day_left_out charge_mw discharge_mw intensity_kg_per_mwh, replace

* every kept hour that moves energy must have an intensity
count if day_left_out == 0 & missing(intensity_kg_per_mwh) & (charge_mw > 1e-9 | discharge_mw > 1e-9)
assert r(N) == 0

bysort local_day: gen byte first_hour = _n == 1
count if first_hour
display "days solved: " r(N)
count if first_hour & day_left_out == 0
display "days kept: " r(N)

keep if day_left_out == 0
replace intensity_kg_per_mwh = 0 if missing(intensity_kg_per_mwh)

gen double kg_discharged = discharge_mw * intensity_kg_per_mwh
gen double kg_charged = charge_mw * intensity_kg_per_mwh

* session 15005: each day, the charge still stored at its end is left out of the charge, at the day's average charging
* intensity (the model's next day starts empty, so that energy was never used)
local eta = sqrt(0.86)
collapse (sum) kg_discharged kg_charged charge_mw discharge_mw, by(local_day local_month)
gen double stored = max(0, `eta' * charge_mw - discharge_mw / `eta')
gen double left = stored / `eta'
gen double kg_left = cond(charge_mw > 1e-9, kg_charged * min(1, left / charge_mw), 0)

quietly summarize kg_discharged
scalar kg_dis = r(sum)
quietly summarize kg_charged
scalar kg_ch = r(sum)
quietly summarize kg_left
scalar kg_l = r(sum)
quietly summarize left
display "MWh per MW still stored at the days' ends: " %9.4f r(sum)
scalar per_mw = (kg_dis - kg_ch + kg_l) / 1000

display "t CO2 avoided per MW: " %9.4f per_mw
display "t CO2 avoided for `mw' MW: " %12.0fc per_mw * `mw'

collapse (sum) kg_discharged kg_charged kg_left, by(local_month)
gen double t_per_mw = (kg_discharged - kg_charged + kg_left) / 1000
list local_month t_per_mw, noobs
