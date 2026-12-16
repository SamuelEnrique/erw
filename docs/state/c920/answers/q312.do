* Reprint the figures of question q312 of chain 920 from q312.csv (Stata; not run here).
* For how many hours of 2026 did Texas's grid batteries give more power than its coal plants?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q312.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours_2025; expected 8687.0
quietly summarize value if role == "st2025"
scalar f1 = r(N)
display "hours_2025 = " %20.6f f1
* f2 = win_2025; expected 1.0
quietly summarize value if role == "win2025"
scalar f2 = r(N)
display "win_2025 = " %20.6f f2
* f3 = win_share_2025; expected 0.011511453896627144
scalar f3 = f2/f1*100
display "win_share_2025 = " %20.6f f3
* f4 = coal_mean_2025; expected 7243.9402555542765
quietly summarize value if role == "co2025"
scalar f4 = r(mean)
display "coal_mean_2025 = " %20.6f f4
* f5 = coal_min_2025; expected 2002.0
quietly summarize value if role == "co2025"
scalar f5 = r(min)
display "coal_min_2025 = " %20.6f f5
* f6 = st_max_2025; expected 8664.0
quietly summarize value if role == "st2025"
scalar f6 = r(max)
display "st_max_2025 = " %20.6f f6
* f7 = st_max_at_2025; expected 2025-12-23T23:00:00Z
quietly summarize value if role == "st2025"
levelsof label if role == "st2025" & value == r(max), local(f7) clean
display "st_max_at_2025 = `f7'"
* f8 = hours_2026; expected 8352.0
quietly summarize value if role == "st2026"
scalar f8 = r(N)
display "hours_2026 = " %20.6f f8
* f9 = win_2026; expected 98.0
quietly summarize value if role == "win2026"
scalar f9 = r(N)
display "win_2026 = " %20.6f f9
* f10 = win_share_2026; expected 1.1733716475095786
scalar f10 = f9/f8*100
display "win_share_2026 = " %20.6f f10
* f11 = coal_mean_2026; expected 7073.035320881226
quietly summarize value if role == "co2026"
scalar f11 = r(mean)
display "coal_mean_2026 = " %20.6f f11
* f12 = coal_min_2026; expected 1976.0
quietly summarize value if role == "co2026"
scalar f12 = r(min)
display "coal_min_2026 = " %20.6f f12
* f13 = st_max_2026; expected 11928.0
quietly summarize value if role == "st2026"
scalar f13 = r(max)
display "st_max_2026 = " %20.6f f13
* f14 = st_max_at_2026; expected 2026-09-03T00:00:00Z
quietly summarize value if role == "st2026"
levelsof label if role == "st2026" & value == r(max), local(f14) clean
display "st_max_at_2026 = `f14'"
