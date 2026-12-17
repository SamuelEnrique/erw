* Reprint the figures of question q700 of chain 920 from q700.csv (Stata; not run here).
* How much solar capacity does Luxembourg have, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q700.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = solar_mw_2014; expected 109.933
quietly summarize value if role == "ssl03_net_maximum_power_2014"
assert r(N) == 1
scalar f1 = r(mean)
display "solar_mw_2014 = " %20.6f f1
* f2 = solar_mw_2024; expected 549.797
quietly summarize value if role == "ssl03_net_maximum_power_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "solar_mw_2024 = " %20.6f f2
* f3 = solar_stations_2014; expected 5500.0
quietly summarize value if role == "ssl03_power_stations_2014"
assert r(N) == 1
scalar f3 = r(mean)
display "solar_stations_2014 = " %20.6f f3
* f4 = solar_stations_2024; expected 22610.0
quietly summarize value if role == "ssl03_power_stations_2024"
assert r(N) == 1
scalar f4 = r(mean)
display "solar_stations_2024 = " %20.6f f4
* f5 = total_mw_2024; expected 2266.861
quietly summarize value if role == "l01_net_maximum_power_2024"
assert r(N) == 1
scalar f5 = r(mean)
display "total_mw_2024 = " %20.6f f5
