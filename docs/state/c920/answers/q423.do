* Reprint the figures of question q423 of chain 920 from q423.csv (Stata; not run here).
* Does Ontario use the most power on a winter evening or on a summer afternoon?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q423.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = peak_winter_2025; expected 21940.0
quietly summarize value if role == "winter_2025"
scalar f1 = r(max)
display "peak_winter_2025 = " %20.6f f1
* f2 = hours_winter_2025; expected 1416.0
quietly summarize value if role == "winter_2025"
scalar f2 = r(N)
display "hours_winter_2025 = " %20.6f f2
* f3 = peak_summer_2025; expected 24862.0
quietly summarize value if role == "summer_2025"
scalar f3 = r(max)
display "peak_summer_2025 = " %20.6f f3
* f4 = hours_summer_2025; expected 2208.0
quietly summarize value if role == "summer_2025"
scalar f4 = r(N)
display "hours_summer_2025 = " %20.6f f4
* f5 = peak_winter_2526; expected 22042.0
quietly summarize value if role == "winter_2526"
scalar f5 = r(max)
display "peak_winter_2526 = " %20.6f f5
* f6 = hours_winter_2526; expected 2160.0
quietly summarize value if role == "winter_2526"
scalar f6 = r(N)
display "hours_winter_2526 = " %20.6f f6
* f7 = peak_summer_2026; expected 25646.0
quietly summarize value if role == "summer_2026"
scalar f7 = r(max)
display "peak_summer_2026 = " %20.6f f7
* f8 = hours_summer_2026; expected 2208.0
quietly summarize value if role == "summer_2026"
scalar f8 = r(N)
display "hours_summer_2026 = " %20.6f f8
