* Reprint the figures of question q34 of chain 920 from q34.csv (Stata; not run here).
* What was the dearest hour of the year for power in Texas, and when was it?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q34.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dearest_day_2024; expected 345.9856
quietly summarize value if role == "mean2024"
scalar f1 = r(max)
display "dearest_day_2024 = " %20.6f f1
* f2 = dearest_day_2024_date; expected 2024-05-08
quietly summarize value if role == "mean2024"
levelsof label if role == "mean2024" & value == r(max), local(f2) clean
display "dearest_day_2024_date = `f2'"
* f3 = dearest_interval_2024; expected 4981.33
quietly summarize value if role == "max2024"
scalar f3 = r(max)
display "dearest_interval_2024 = " %20.6f f3
* f4 = dearest_interval_2024_date; expected 2024-05-08
quietly summarize value if role == "max2024"
levelsof label if role == "max2024" & value == r(max), local(f4) clean
display "dearest_interval_2024_date = `f4'"
* f5 = cheapest_day_2024; expected -2.3852
quietly summarize value if role == "mean2024"
scalar f5 = r(min)
display "cheapest_day_2024 = " %20.6f f5
* f6 = cheapest_day_2024_date; expected 2024-04-13
quietly summarize value if role == "mean2024"
levelsof label if role == "mean2024" & value == r(min), local(f6) clean
display "cheapest_day_2024_date = `f6'"
* f7 = mean_day_2024; expected 26.825160382513662
quietly summarize value if role == "mean2024"
scalar f7 = r(mean)
display "mean_day_2024 = " %20.6f f7
* f8 = dearest_day_2025; expected 136.1603
quietly summarize value if role == "mean2025"
scalar f8 = r(max)
display "dearest_day_2025 = " %20.6f f8
* f9 = dearest_day_2025_date; expected 2025-05-16
quietly summarize value if role == "mean2025"
levelsof label if role == "mean2025" & value == r(max), local(f9) clean
display "dearest_day_2025_date = `f9'"
* f10 = dearest_interval_2025; expected 3553.1
quietly summarize value if role == "max2025"
scalar f10 = r(max)
display "dearest_interval_2025 = " %20.6f f10
* f11 = dearest_interval_2025_date; expected 2025-04-07
quietly summarize value if role == "max2025"
levelsof label if role == "max2025" & value == r(max), local(f11) clean
display "dearest_interval_2025_date = `f11'"
* f12 = cheapest_day_2025; expected -10.6556
quietly summarize value if role == "mean2025"
scalar f12 = r(min)
display "cheapest_day_2025 = " %20.6f f12
* f13 = cheapest_day_2025_date; expected 2025-01-05
quietly summarize value if role == "mean2025"
levelsof label if role == "mean2025" & value == r(min), local(f13) clean
display "cheapest_day_2025_date = `f13'"
* f14 = mean_day_2025; expected 32.49130821917808
quietly summarize value if role == "mean2025"
scalar f14 = r(mean)
display "mean_day_2025 = " %20.6f f14
* f15 = dearest_day_2026; expected 262.8035
quietly summarize value if role == "mean2026"
scalar f15 = r(max)
display "dearest_day_2026 = " %20.6f f15
* f16 = dearest_day_2026_date; expected 2026-01-25
quietly summarize value if role == "mean2026"
levelsof label if role == "mean2026" & value == r(max), local(f16) clean
display "dearest_day_2026_date = `f16'"
* f17 = dearest_interval_2026; expected 1281.45
quietly summarize value if role == "max2026"
scalar f17 = r(max)
display "dearest_interval_2026 = " %20.6f f17
* f18 = dearest_interval_2026_date; expected 2026-01-28
quietly summarize value if role == "max2026"
levelsof label if role == "max2026" & value == r(max), local(f18) clean
display "dearest_interval_2026_date = `f18'"
* f19 = cheapest_day_2026; expected 3.31
quietly summarize value if role == "mean2026"
scalar f19 = r(min)
display "cheapest_day_2026 = " %20.6f f19
* f20 = cheapest_day_2026_date; expected 2026-02-24
quietly summarize value if role == "mean2026"
levelsof label if role == "mean2026" & value == r(min), local(f20) clean
display "cheapest_day_2026_date = `f20'"
* f21 = mean_day_2026; expected 31.815169452449567
quietly summarize value if role == "mean2026"
scalar f21 = r(mean)
display "mean_day_2026 = " %20.6f f21
