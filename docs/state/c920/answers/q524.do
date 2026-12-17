* Reprint the figures of question q524 of chain 920 from q524.csv (Stata; not run here).
* How much more natural gas does Europe use in a winter month than in a summer month?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q524.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jan_2026; expected 539828054.167
quietly summarize value if role == "jan"
assert r(N) == 1
scalar f1 = r(mean)
display "jan_2026 = " %20.6f f1
* f2 = jul_2025; expected 195602428.056
quietly summarize value if role == "jul"
assert r(N) == 1
scalar f2 = r(mean)
display "jul_2025 = " %20.6f f2
* f3 = jan_over_jul; expected 2.7598228689290605
scalar f3 = f1/f2
display "jan_over_jul = " %20.6f f3
* f4 = winter_2025_26; expected 1398614635.8330002
quietly summarize value if role == "w"
scalar f4 = r(sum)
display "winter_2025_26 = " %20.6f f4
* f5 = summer_2025; expected 559589534.723
quietly summarize value if role == "s"
scalar f5 = r(sum)
display "summer_2025 = " %20.6f f5
* f6 = winter_over_summer; expected 2.499358099191977
scalar f6 = f4/f5
display "winter_over_summer = " %20.6f f6
* f7 = max_month_value; expected 615625750.0
quietly summarize value if role == "all"
scalar f7 = r(max)
display "max_month_value = " %20.6f f7
* f8 = max_month; expected 2017-01
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f8) clean
display "max_month = `f8'"
* f9 = months_held; expected 140.0
quietly summarize value if role == "all"
scalar f9 = r(N)
display "months_held = " %20.6f f9
