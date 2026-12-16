* Reprint the figures of question q304 of chain 920 from q304.csv (Stata; not run here).
* Was summer 2026 hotter than summer 2025, counted in cooling degree days, and than the summers before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q304.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = summer_2024; expected 942.0
quietly summarize value if role == "s2024"
scalar f1 = r(sum)
display "summer_2024 = " %20.6f f1
* f2 = summer_days_2024; expected 92.0
quietly summarize value if role == "s2024"
scalar f2 = r(N)
display "summer_days_2024 = " %20.6f f2
* f3 = ytd_2024; expected 1352.0
quietly summarize value if role == "t2024"
scalar f3 = r(sum)
display "ytd_2024 = " %20.6f f3
* f4 = ytd_days_2024; expected 295.0
quietly summarize value if role == "t2024"
scalar f4 = r(N)
display "ytd_days_2024 = " %20.6f f4
* f5 = summer_2025; expected 911.0
quietly summarize value if role == "s2025"
scalar f5 = r(sum)
display "summer_2025 = " %20.6f f5
* f6 = summer_days_2025; expected 92.0
quietly summarize value if role == "s2025"
scalar f6 = r(N)
display "summer_days_2025 = " %20.6f f6
* f7 = ytd_2025; expected 1299.0
quietly summarize value if role == "t2025"
scalar f7 = r(sum)
display "ytd_2025 = " %20.6f f7
* f8 = ytd_days_2025; expected 294.0
quietly summarize value if role == "t2025"
scalar f8 = r(N)
display "ytd_days_2025 = " %20.6f f8
* f9 = summer_2026; expected 958.0
quietly summarize value if role == "s2026"
scalar f9 = r(sum)
display "summer_2026 = " %20.6f f9
* f10 = summer_days_2026; expected 92.0
quietly summarize value if role == "s2026"
scalar f10 = r(N)
display "summer_days_2026 = " %20.6f f10
* f11 = ytd_2026; expected 1464.0
quietly summarize value if role == "t2026"
scalar f11 = r(sum)
display "ytd_2026 = " %20.6f f11
* f12 = ytd_days_2026; expected 294.0
quietly summarize value if role == "t2026"
scalar f12 = r(N)
display "ytd_days_2026 = " %20.6f f12
* f13 = summer_pct_2026_2024; expected 1.698513800424628
scalar f13 = (f9/f1-1)*100
display "summer_pct_2026_2024 = " %20.6f f13
* f14 = ytd_pct_2026_2024; expected 8.284023668639051
scalar f14 = (f11/f3-1)*100
display "ytd_pct_2026_2024 = " %20.6f f14
* f15 = summer_pct_2026_2025; expected 5.159165751920969
scalar f15 = (f9/f5-1)*100
display "summer_pct_2026_2025 = " %20.6f f15
* f16 = ytd_pct_2026_2025; expected 12.702078521939963
scalar f16 = (f11/f7-1)*100
display "ytd_pct_2026_2025 = " %20.6f f16
