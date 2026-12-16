* Reprint the figures of question q419 of chain 920 from q419.csv (Stata; not run here).
* How much of Brazil's electricity comes from water?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q419.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = br_total; expected 700393164.4015
quietly summarize value if role == "br"
scalar f1 = r(sum)
display "br_total = " %20.6f f1
* f2 = br_hydro; expected 403804854.433
quietly summarize value if role == "brh"
scalar f2 = r(sum)
display "br_hydro = " %20.6f f2
* f3 = hydro_share_br_2025; expected 57.65402561831958
scalar f3 = f2/f1*100
display "hydro_share_br_2025 = " %20.6f f3
* f4 = us_hydro; expected 241302575.78
quietly summarize value if role == "ush"
scalar f4 = r(sum)
display "us_hydro = " %20.6f f4
* f5 = us_all; expected 4425028525.98
quietly summarize value if role == "usall"
scalar f5 = r(sum)
display "us_all = " %20.6f f5
* f6 = hydro_share_us_2025; expected 5.4531304004771215
scalar f6 = f4/f5*100
display "hydro_share_us_2025 = " %20.6f f6
* f7 = br_thermal; expected 89377242.6395
quietly summarize value if role == "br_thermal"
scalar f7 = r(sum)
display "br_thermal = " %20.6f f7
* f8 = thermal_share_br_2025; expected 12.76101012720115
scalar f8 = f7/f1*100
display "thermal_share_br_2025 = " %20.6f f8
* f9 = br_wind; expected 115378410.9
quietly summarize value if role == "br_wind"
scalar f9 = r(sum)
display "br_wind = " %20.6f f9
* f10 = wind_share_br_2025; expected 16.47337763477363
scalar f10 = f9/f1*100
display "wind_share_br_2025 = " %20.6f f10
* f11 = br_solar; expected 91832656.429
quietly summarize value if role == "br_solar"
scalar f11 = r(sum)
display "br_solar = " %20.6f f11
* f12 = solar_share_br_2025; expected 13.11158661970564
scalar f12 = f11/f1*100
display "solar_share_br_2025 = " %20.6f f12
