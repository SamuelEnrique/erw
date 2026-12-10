* ERW, What a battery earns (/cost-of-power/battery): both CO2 rows of the default case, at the grid's average rate and at EPA AVERT's marginal rate, rebuilt from erw_2026_battery_carbon_marginal.csv.

* The default case: ERCOT, a 4-hour battery, perfect foresight, round trip 86 percent, one cycle a day, 100 MW. Method: docs/methods/battery_carbon.md, section 7 (chain 840, session 15802).

* The same hours twice, once with each rate: energy discharged times the rate, less energy charged times the rate. Days marked day_left_out are left out of both. Each day, the charge still stored at its end is left out of the charge, at the day's average charging rate. Average: EIA (carbon_intensity_hourly). Marginal: EPA AVERT, the hour of day and month, 2023 fleet (epa_avert_marginal_co2_hourly).

* The file has 13 comment lines; the column names are on line 14 and the hours start on line 15.

* Not run: Stata is not on the machine that wrote it; its Python mirror (erw_2026_battery_carbon_marginal_replication.py) was run and printed, for November 2025 to October 2026 (built 10 December 2026):

*   days solved 364, kept 359, left out 5

*   average rate: t CO2 avoided per MW 47.2056; for 100 MW 4,721

*   marginal rate: t CO2 avoided per MW -99.4235; for 100 MW -9,942 (added)

clear all
set more off
local mw = 100
local eta = sqrt(0.86)

import delimited using "erw_2026_battery_carbon_marginal.csv", varnames(14) rowrange(15) stringcols(1 2 3) clear
destring day_left_out charge_mw discharge_mw average_kg_per_mwh marginal_kg_per_mwh, replace

foreach r in average marginal {
    count if day_left_out == 0 & missing(`r'_kg_per_mwh) & (charge_mw > 1e-9 | discharge_mw > 1e-9)
    assert r(N) == 0
}

bysort local_day: gen byte first_hour = _n == 1
count if first_hour
display "days solved: " r(N)
count if first_hour & day_left_out == 0
display "days kept: " r(N)
keep if day_left_out == 0

foreach r in average marginal {
    preserve
    replace `r'_kg_per_mwh = 0 if missing(`r'_kg_per_mwh)
    gen double kg_discharged = discharge_mw * `r'_kg_per_mwh
    gen double kg_charged = charge_mw * `r'_kg_per_mwh
    collapse (sum) kg_discharged kg_charged charge_mw discharge_mw, by(local_day)
    gen double left = max(0, `eta' * charge_mw - discharge_mw / `eta') / `eta'
    gen double kg_left = cond(charge_mw > 1e-9, kg_charged * min(1, left / charge_mw), 0)
    quietly summarize kg_discharged
    scalar kg_dis = r(sum)
    quietly summarize kg_charged
    scalar kg_ch = r(sum)
    quietly summarize kg_left
    scalar kg_l = r(sum)
    scalar per_mw = (kg_dis - kg_ch + kg_l) / 1000
    display "`r' rate: t CO2 avoided per MW " %9.4f per_mw "; for `mw' MW " %12.0fc per_mw * `mw' " (negative: added)"
    restore
}
