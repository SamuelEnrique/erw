* ERW, What a battery earns (/cost-of-power/battery, ERCOT): the battery's ancillary income between two bounds, rebuilt from erw_2026_battery_as_bounds.csv.

* The default case: ERCOT, a 4-hour battery, perfect foresight. Method: docs/methods/battery_stack.md, "Ancillary income between two bounds" (chain 900).

* Upper bound: the ERW's model, reserves sold at each hour's day-ahead clearing price as far as its MW allow, every MW offered cleared (battery_stack_monthly). Lower bound: ERCOT's storage fleet's day-ahead awards for the same services, per MW of every storage resource, one with no award included (ercot_storage_dam_awards_monthly). Only the months both tables hold whole (whole = 1) are summed.

* The file has 4 comment lines; the column names are on line 5 and the rows start on line 6.

* Not run: Stata is not on the machine that wrote it; its Python mirror (erw_2026_battery_as_bounds_replication.py) was run and printed, for the 8 whole months January to August 2026 (built 14 December 2026), in USD per kW:

*   ancillary: upper (model) 17.10, lower (fleet) 3.00, lower over upper 17.5%

*   the class 4 hours and over, 7 whole months February to August 2026, 9.9 to 750.0 MW: model 10.45, fleet 1.64, class 0.01

clear all
set more off
local strategy "foresight"
local hours "4"

import delimited using "erw_2026_battery_as_bounds.csv", varnames(5) rowrange(6) stringcols(1 2 3 5 9) clear
destring whole upper_usd_per_mw fleet_usd_per_mw class_usd_per_mw fleet_mw class_mw, replace
keep if strategy == "`strategy'" & hours == "`hours'"

preserve
keep if whole == 1
collapse (sum) upper = upper_usd_per_mw lower = fleet_usd_per_mw (count) months = upper_usd_per_mw, by(service)
replace upper = upper / 1000
replace lower = lower / 1000
gen share_pct = 100 * lower / upper
display "USD per kW over the months both tables hold whole"
list service months upper lower share_pct, noobs clean
restore

preserve
keep if whole == 1 & service == "ancillary" & class_mw > 0 & !missing(class_usd_per_mw)
summarize class_mw
collapse (sum) model = upper_usd_per_mw fleet = fleet_usd_per_mw class = class_usd_per_mw (count) months = upper_usd_per_mw
foreach v in model fleet class {
    replace `v' = `v' / 1000
}
display "the class, the whole months it holds MW, ancillary in USD per kW"
list months model fleet class, noobs clean
restore
