* Reprint the figures of question q97 of chain 920 from q97.csv (Stata; not run here).
* How much did the country's wind farms make in their best month, against coal in that month?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q97.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_best_mwh; expected 52358615.46
quietly summarize value if role == "wind"
scalar f1 = r(max)
display "wind_best_mwh = " %20.6f f1
* f2 = wind_best_month; expected 2026-03
quietly summarize value if role == "wind"
levelsof label if role == "wind" & value == r(max), local(f2) clean
display "wind_best_month = `f2'"
* f3 = coal_that_month_mwh; expected 43696277.72
quietly summarize value if role == "coal_best"
assert r(N) == 1
scalar f3 = r(mean)
display "coal_that_month_mwh = " %20.6f f3
* f4 = wind_that_month_mwh; expected 52358615.46
quietly summarize value if role == "wind_best"
assert r(N) == 1
scalar f4 = r(mean)
display "wind_that_month_mwh = " %20.6f f4
* f5 = wind_vs_coal_pct; expected 19.8239717247934
scalar f5 = (f4/f3-1)*100
display "wind_vs_coal_pct = " %20.6f f5
* f6 = months_wind_beat; expected 6.0
quietly summarize value if role == "wind_beat"
scalar f6 = r(N)
display "months_wind_beat = " %20.6f f6
* f7 = months_wind_beat_26; expected 2.0
quietly summarize value if role == "wind_beat_26"
scalar f7 = r(N)
display "months_wind_beat_26 = " %20.6f f7
* f8 = months_26; expected 9.0
quietly summarize value if role == "m26"
scalar f8 = r(N)
display "months_26 = " %20.6f f8
