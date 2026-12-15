* Reprint the figures of question q84 of chain 920 from q84.csv (Stata; not run here).
* How many hours of 2026 did Texas's demand pass 80 GW, against 2025?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q84.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours26; expected 636.0
quietly summarize value if role == "h26"
scalar f1 = r(N)
display "hours26 = " %20.6f f1
* f2 = hours25; expected 118.0
quietly summarize value if role == "h25"
scalar f2 = r(N)
display "hours25 = " %20.6f f2
* f3 = max26_mw; expected 91075.0
quietly summarize value if role == "max26"
assert r(N) == 1
scalar f3 = r(mean)
display "max26_mw = " %20.6f f3
* f4 = max26_hour; expected 2026-07-22 17:00
quietly summarize value if role == "max26"
levelsof label if role == "max26" & value == r(max), local(f4) clean
display "max26_hour = `f4'"
* f5 = max25_mw; expected 83597.0
quietly summarize value if role == "max25"
assert r(N) == 1
scalar f5 = r(mean)
display "max25_mw = " %20.6f f5
* f6 = max25_hour; expected 2025-08-18 17:00
quietly summarize value if role == "max25"
levelsof label if role == "max25" & value == r(max), local(f6) clean
display "max25_hour = `f6'"
* f7 = max_2019_2025_mw; expected 85544.0
quietly summarize value if role == "ymax_before"
scalar f7 = r(max)
display "max_2019_2025_mw = " %20.6f f7
* f8 = max_2019_2025_year; expected 2024
quietly summarize value if role == "ymax_before"
levelsof label if role == "ymax_before" & value == r(max), local(f8) clean
display "max_2019_2025_year = `f8'"
* f9 = above_old_max_mw; expected 5531.0
scalar f9 = f3-f7
display "above_old_max_mw = " %20.6f f9
* f10 = summer26_degF; expected 84.36666666666667
quietly summarize value if role == "t26"
scalar f10 = r(mean)
display "summer26_degF = " %20.6f f10
* f11 = summer25_degF; expected 82.33333333333333
quietly summarize value if role == "t25"
scalar f11 = r(mean)
display "summer25_degF = " %20.6f f11
* f12 = summer23_degF; expected 85.36666666666667
quietly summarize value if role == "t23"
scalar f12 = r(mean)
display "summer23_degF = " %20.6f f12
* f13 = summer26_vs_25_degF; expected 2.0333333333333456
scalar f13 = f10-f11
display "summer26_vs_25_degF = " %20.6f f13
* f14 = summer26_vs_23_degF; expected -1.0
scalar f14 = f10-f12
display "summer26_vs_23_degF = " %20.6f f14
