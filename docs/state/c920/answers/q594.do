* Reprint the figures of question q594 of chain 920 from q594.csv (Stata; not run here).
* How fast has Britain's battery storage grown since 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q594.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = battery_mw_2025; expected 7511.631
quietly summarize value if role == "b25"
assert r(N) == 1
scalar f1 = r(mean)
display "battery_mw_2025 = " %20.6f f1
* f2 = battery_mw_2020; expected 1097.112
quietly summarize value if role == "b20"
assert r(N) == 1
scalar f2 = r(mean)
display "battery_mw_2020 = " %20.6f f2
* f3 = battery_mw_2024; expected 5209.906
quietly summarize value if role == "b24"
assert r(N) == 1
scalar f3 = r(mean)
display "battery_mw_2024 = " %20.6f f3
* f4 = pumped_mw_2025; expected 2744.0
quietly summarize value if role == "p25"
assert r(N) == 1
scalar f4 = r(mean)
display "pumped_mw_2025 = " %20.6f f4
* f5 = battery_multiple_2020_2025; expected 6.846731236191018
scalar f5 = f1/f2
display "battery_multiple_2020_2025 = " %20.6f f5
