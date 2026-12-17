* Reprint the figures of question q696 of chain 920 from q696.csv (Stata; not run here).
* In the darkest, calmest hour of last winter, how much wind and solar power could Texas's grid count on?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q696.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours_both; expected 1855.0
quietly summarize value if role == "b"
scalar f1 = r(N)
display "hours_both = " %20.6f f1
* f2 = min_hour; expected 2026-10-31T12:00:00Z
quietly summarize value if role == "b"
levelsof label if role == "b" & value == r(min), local(f2) clean
display "min_hour = `f2'"
* f3 = min_mw; expected 988.1
quietly summarize value if role == "b"
scalar f3 = r(min)
display "min_mw = " %20.6f f3
* f4 = mean_mw; expected 20795.675665768194
quietly summarize value if role == "b"
scalar f4 = r(mean)
display "mean_mw = " %20.6f f4
* f5 = min_wind_mw; expected 978.14
quietly summarize value if role == "wlo"
assert r(N) == 1
scalar f5 = r(mean)
display "min_wind_mw = " %20.6f f5
* f6 = min_solar_mw; expected 9.96
quietly summarize value if role == "slo"
assert r(N) == 1
scalar f6 = r(mean)
display "min_solar_mw = " %20.6f f6
