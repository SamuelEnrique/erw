* Reprint the figures of question q114 of chain 920 from q114.csv (Stata; not run here).
* How many Americans work in clean energy, against fossil fuels?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q114.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = solar_jobs; expected 359372.6286725152
quietly summarize value if role == "solar"
scalar f1 = r(sum)
display "solar_jobs = " %20.6f f1
* f2 = wind_jobs; expected 130286.5544205358
quietly summarize value if role == "wind"
scalar f2 = r(sum)
display "wind_jobs = " %20.6f f2
* f3 = coal_jobs; expected 125384.02544314062
quietly summarize value if role == "coal"
scalar f3 = r(sum)
display "coal_jobs = " %20.6f f3
* f4 = gas_jobs; expected 369592.98202675505
quietly summarize value if role == "gas"
scalar f4 = r(sum)
display "gas_jobs = " %20.6f f4
* f5 = oil_jobs; expected 544854.6971238562
quietly summarize value if role == "oil"
scalar f5 = r(sum)
display "oil_jobs = " %20.6f f5
* f6 = ee_jobs; expected 2360303.200493801
quietly summarize value if role == "ee"
scalar f6 = r(sum)
display "ee_jobs = " %20.6f f6
* f7 = batt_jobs; expected 80926.74096297171
quietly summarize value if role == "batt"
scalar f7 = r(sum)
display "batt_jobs = " %20.6f f7
* f8 = fossil_jobs; expected 1039831.7045937518
quietly summarize value if role == "fossil"
scalar f8 = r(sum)
display "fossil_jobs = " %20.6f f8
* f9 = sunwind_jobs; expected 489659.183093051
quietly summarize value if role == "sunwind"
scalar f9 = r(sum)
display "sunwind_jobs = " %20.6f f9
* f10 = solar_over_coal; expected 2.866175554680083
scalar f10 = f1/f3
display "solar_over_coal = " %20.6f f10
* f11 = sunwind_over_fossil; expected 0.47090234018624605
scalar f11 = f9/f8
display "sunwind_over_fossil = " %20.6f f11
