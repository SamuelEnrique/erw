* Reproduces chart_3.csv from the ERW table afdc_vehicle_registrations_annual: entity afdc_reg:US, variable registrations_ev.
* Written by runs/c905/ready.py on 2026-12-14. Run from the repository's folder: do chart_3.do
clear
local path "warehouse/output/afdc_vehicle_registrations_annual.csv"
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
keep if entity == "afdc_reg:US"
keep if variable == "registrations_ev"
gen period = substr(ts_utc, 1, 10)
destring value, replace force
capture confirm variable unit
if !_rc keep if unit == "count"
capture confirm variable x_projected
if !_rc drop if lower(x_projected) == "projected"
drop if missing(value)
keep period value
sort period
list, clean noobs
