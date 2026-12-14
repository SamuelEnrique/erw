* Reproduces chart_1.csv from the ERW table afdc_station_counts_annual: entity afdc_st:US, variable ev_ports_dc_fast.
* Written by runs/c905/ready.py on 2026-12-14. Run from the repository's folder: do chart_1.do
clear
local path "warehouse/output/afdc_station_counts_annual.csv"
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
keep if entity == "afdc_st:US"
keep if variable == "ev_ports_dc_fast"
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
