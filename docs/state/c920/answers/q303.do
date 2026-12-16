* Reprint the figures of question q303 of chain 920 from q303.csv (Stata; not run here).
* For how many hours of 2026 did the lower 48 use more than 90% of its busiest hour?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q303.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = max_2025; expected 15349589.0
quietly summarize value if role == "d2025"
scalar f1 = r(max)
display "max_2025 = " %20.6f f1
* f2 = max_day_2025; expected 2025-07-29
quietly summarize value if role == "d2025"
levelsof label if role == "d2025" & value == r(max), local(f2) clean
display "max_day_2025 = `f2'"
* f3 = mean_2025; expected 11776186.320547946
quietly summarize value if role == "d2025"
scalar f3 = r(mean)
display "mean_2025 = " %20.6f f3
* f4 = days_2025; expected 365.0
quietly summarize value if role == "d2025"
scalar f4 = r(N)
display "days_2025 = " %20.6f f4
* f5 = hi_days_2025; expected 42.0
quietly summarize value if role == "hi2025"
scalar f5 = r(N)
display "hi_days_2025 = " %20.6f f5
* f6 = mean_share_2025; expected 76.71988038603473
scalar f6 = f3/f1*100
display "mean_share_2025 = " %20.6f f6
* f7 = hi_share_2025; expected 11.506849315068493
scalar f7 = f5/f4*100
display "hi_share_2025 = " %20.6f f7
* f8 = max_2026; expected 15289292.0
quietly summarize value if role == "d2026"
scalar f8 = r(max)
display "max_2026 = " %20.6f f8
* f9 = max_day_2026; expected 2026-07-02
quietly summarize value if role == "d2026"
levelsof label if role == "d2026" & value == r(max), local(f9) clean
display "max_day_2026 = `f9'"
* f10 = mean_2026; expected 12096973.433139535
quietly summarize value if role == "d2026"
scalar f10 = r(mean)
display "mean_2026 = " %20.6f f10
* f11 = days_2026; expected 344.0
quietly summarize value if role == "d2026"
scalar f11 = r(N)
display "days_2026 = " %20.6f f11
* f12 = hi_days_2026; expected 71.0
quietly summarize value if role == "hi2026"
scalar f12 = r(N)
display "hi_days_2026 = " %20.6f f12
* f13 = mean_share_2026; expected 79.12055988687726
scalar f13 = f10/f8*100
display "mean_share_2026 = " %20.6f f13
* f14 = hi_share_2026; expected 20.63953488372093
scalar f14 = f12/f11*100
display "hi_share_2026 = " %20.6f f14
