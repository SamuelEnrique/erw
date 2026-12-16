* Reprint the figures of question q586 of chain 920 from q586.csv (Stata; not run here).
* Did Ireland use more electricity in the newest November held than five years earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q586.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nov_mwh_2025; expected 2654000.0
quietly summarize value if role == "n25"
assert r(N) == 1
scalar f1 = r(mean)
display "nov_mwh_2025 = " %20.6f f1
* f2 = nov_mwh_2020; expected 2662000.0
quietly summarize value if role == "n20"
assert r(N) == 1
scalar f2 = r(mean)
display "nov_mwh_2020 = " %20.6f f2
* f3 = nov_change_pct; expected -0.3005259203606281
scalar f3 = (f1/f2-1)*100
display "nov_change_pct = " %20.6f f3
* f4 = year_mwh_2025; expected 29583000.0
quietly summarize value if role == "y2025"
scalar f4 = r(sum)
display "year_mwh_2025 = " %20.6f f4
* f5 = year_mwh_2020; expected 29503000.0
quietly summarize value if role == "y2020"
scalar f5 = r(sum)
display "year_mwh_2020 = " %20.6f f5
