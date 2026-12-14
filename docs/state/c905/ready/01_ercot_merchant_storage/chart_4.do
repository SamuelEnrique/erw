* Reproduces chart_4.csv from the ERW table ercot_storage_dam_awards_monthly: entity ercot:esr_fleet, variable revenue_ancillary_usd_per_mw.
* Written by runs/c905/ready.py on 2026-12-14. Run from the repository's folder: do chart_4.do
clear
local path "warehouse/output/ercot_storage_dam_awards_monthly.csv"
* the provenance header's lines begin with #: they are counted and skipped, never read as rows
tempname fh
file open `fh' using "`path'", read text
local skip 0
file read `fh' line
while substr(`"`macval(line)'"', 1, 1) == "#" {
    local skip = `skip' + 1
    file read `fh' line
}
file close `fh'
import delimited using "`path'", rowrange(`=`skip'+2') varnames(`=`skip'+1') stringcols(_all) clear
keep if entity == "ercot:esr_fleet" | inlist(variable, "days_held", "days_in_month")
keep if entity == "ercot:esr_fleet"
gen period = substr(ts_utc, 1, 10)
destring value, replace force
preserve
keep if variable == "days_held"
keep period value
rename value held
tempfile h
save `h'
restore
preserve
keep if variable == "days_in_month"
keep period value
rename value full
tempfile f
save `f'
restore
keep if variable == "revenue_ancillary_usd_per_mw"
merge 1:1 period using `h', nogenerate keep(master match)
merge 1:1 period using `f', nogenerate keep(master match)
* a month the table held in part is not drawn
keep if held >= full & !missing(held, full)
capture confirm variable unit
if !_rc keep if unit == "USD/MW"
capture confirm variable x_projected
if !_rc drop if lower(x_projected) == "projected"
drop if missing(value)
keep period value
sort period
list, clean noobs
