* Reprint the figures of question q63 of chain 920 from q63.csv (Stata; not run here).
* In Texas, was power on New Year's Day 2026 cheaper or dearer than on an ordinary January day?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q63.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nyd_da; expected 20.1671
quietly summarize value if role == "nyd_da"
assert r(N) == 1
scalar f1 = r(mean)
display "nyd_da = " %20.6f f1
* f2 = wk_da_mean; expected 20.40872
quietly summarize value if role == "wk_da"
scalar f2 = r(mean)
display "wk_da_mean = " %20.6f f2
* f3 = nyd_vs_wk_da_pct; expected -1.1839057030524125
scalar f3 = (f1/f2-1)*100
display "nyd_vs_wk_da_pct = " %20.6f f3
* f4 = wk_days; expected 10.0
quietly summarize value if role == "wk_da"
scalar f4 = r(N)
display "wk_days = " %20.6f f4
* f5 = nyd_rt; expected 18.2406
quietly summarize value if role == "nyd_rt"
assert r(N) == 1
scalar f5 = r(mean)
display "nyd_rt = " %20.6f f5
* f6 = wk_rt_mean; expected 20.08168
quietly summarize value if role == "wk_rt"
scalar f6 = r(mean)
display "wk_rt_mean = " %20.6f f6
* f7 = nyd_vs_wk_rt_pct; expected -9.167958059285864
scalar f7 = (f5/f6-1)*100
display "nyd_vs_wk_rt_pct = " %20.6f f7
