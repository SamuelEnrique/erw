* Reprint the figures of question q41 of chain 920 from q41.csv (Stata; not run here).
* When this winter's first hard cold came, how much more electricity did the country use than on a mild autumn day?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q41.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = cold_mwh; expected 14499670.0
quietly summarize value if role == "cold"
assert r(N) == 1
scalar f1 = r(mean)
display "cold_mwh = " %20.6f f1
* f2 = summer_peak_day_mwh; expected 15289292.0
quietly summarize value if role == "summer"
assert r(N) == 1
scalar f2 = r(mean)
display "summer_peak_day_mwh = " %20.6f f2
* f3 = oct25_mean_mwh; expected 10725407.451612903
quietly summarize value if role == "oct25"
scalar f3 = r(mean)
display "oct25_mean_mwh = " %20.6f f3
* f4 = winter2526_max_mwh; expected 14499670.0
quietly summarize value if role == "winter2526"
scalar f4 = r(max)
display "winter2526_max_mwh = " %20.6f f4
* f5 = winter2526_max_day; expected 2026-01-27
quietly summarize value if role == "winter2526"
levelsof label if role == "winter2526" & value == r(max), local(f5) clean
display "winter2526_max_day = `f5'"
* f6 = cold_vs_oct_pct; expected 35.1899222981922
scalar f6 = (f1/f3-1)*100
display "cold_vs_oct_pct = " %20.6f f6
* f7 = cold_share_of_summer_pct; expected 94.83545739070193
scalar f7 = f1/f2*100
display "cold_share_of_summer_pct = " %20.6f f7
* f8 = w26_max_mwh; expected 11736641.0
quietly summarize value if role == "w26"
scalar f8 = r(max)
display "w26_max_mwh = " %20.6f f8
* f9 = w26_max_day; expected 2026-12-08
quietly summarize value if role == "w26"
levelsof label if role == "w26" & value == r(max), local(f9) clean
display "w26_max_day = `f9'"
* f10 = w25_max_mwh; expected 12599682.0
quietly summarize value if role == "w25"
scalar f10 = r(max)
display "w25_max_mwh = " %20.6f f10
* f11 = w25_max_day; expected 2025-12-04
quietly summarize value if role == "w25"
levelsof label if role == "w25" & value == r(max), local(f11) clean
display "w25_max_day = `f11'"
* f12 = w26_vs_w25_max_pct; expected -6.849704619529284
scalar f12 = (f8/f10-1)*100
display "w26_vs_w25_max_pct = " %20.6f f12
