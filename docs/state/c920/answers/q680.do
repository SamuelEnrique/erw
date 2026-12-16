* Reprint the figures of question q680 of chain 920 from q680.csv (Stata; not run here).
* How much power station capacity does Scotland have, against Wales and Northern Ireland?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q680.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = england_wales_capacity_share; expected 0.7977
quietly summarize value if role == "england_wales_capacity_share"
assert r(N) == 1
scalar f1 = r(mean)
display "england_wales_capacity_share = " %20.6f f1
* f2 = england_wales_derated_capacity; expected 49399.7383
quietly summarize value if role == "england_wales_derated_capacity"
assert r(N) == 1
scalar f2 = r(mean)
display "england_wales_derated_capacity = " %20.6f f2
* f3 = northern_ireland_capacity_share; expected 0.0367
quietly summarize value if role == "northern_ireland_capacity_share"
assert r(N) == 1
scalar f3 = r(mean)
display "northern_ireland_capacity_share = " %20.6f f3
* f4 = northern_ireland_derated_capacity; expected 2275.9475
quietly summarize value if role == "northern_ireland_derated_capacity"
assert r(N) == 1
scalar f4 = r(mean)
display "northern_ireland_derated_capacity = " %20.6f f4
* f5 = scotland_capacity_share; expected 0.1656
quietly summarize value if role == "scotland_capacity_share"
assert r(N) == 1
scalar f5 = r(mean)
display "scotland_capacity_share = " %20.6f f5
* f6 = scotland_derated_capacity; expected 10255.5258
quietly summarize value if role == "scotland_derated_capacity"
assert r(N) == 1
scalar f6 = r(mean)
display "scotland_derated_capacity = " %20.6f f6
