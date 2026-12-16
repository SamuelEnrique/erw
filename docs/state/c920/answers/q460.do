* Reprint the figures of question q460 of chain 920 from q460.csv (Stata; not run here).
* Did Alberta use more electricity in its busiest hour last winter than ever before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q460.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours; expected 15853.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "hours = " %20.6f f1
* f2 = peak_all; expected 12785.0
quietly summarize value if role == "all"
scalar f2 = r(max)
display "peak_all = " %20.6f f2
* f3 = peak_all_hour; expected 2025-12-12T00:00:00Z
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f3) clean
display "peak_all_hour = `f3'"
* f4 = peak_janfeb_2025; expected 12211.0
quietly summarize value if role == "peak_janfeb_2025"
scalar f4 = r(max)
display "peak_janfeb_2025 = " %20.6f f4
* f5 = peak_janfeb_2025_hour; expected 2025-02-04T01:00:00Z
quietly summarize value if role == "peak_janfeb_2025"
levelsof label if role == "peak_janfeb_2025" & value == r(max), local(f5) clean
display "peak_janfeb_2025_hour = `f5'"
* f6 = peak_summer_2025; expected 12005.0
quietly summarize value if role == "peak_summer_2025"
scalar f6 = r(max)
display "peak_summer_2025 = " %20.6f f6
* f7 = peak_summer_2025_hour; expected 2025-08-27T23:00:00Z
quietly summarize value if role == "peak_summer_2025"
levelsof label if role == "peak_summer_2025" & value == r(max), local(f7) clean
display "peak_summer_2025_hour = `f7'"
* f8 = peak_winter_2025_26; expected 12785.0
quietly summarize value if role == "peak_winter_2025_26"
scalar f8 = r(max)
display "peak_winter_2025_26 = " %20.6f f8
* f9 = peak_winter_2025_26_hour; expected 2025-12-12T00:00:00Z
quietly summarize value if role == "peak_winter_2025_26"
levelsof label if role == "peak_winter_2025_26" & value == r(max), local(f9) clean
display "peak_winter_2025_26_hour = `f9'"
* f10 = peak_summer_2026; expected 12390.0
quietly summarize value if role == "peak_summer_2026"
scalar f10 = r(max)
display "peak_summer_2026 = " %20.6f f10
* f11 = peak_summer_2026_hour; expected 2026-07-17T22:00:00Z
quietly summarize value if role == "peak_summer_2026"
levelsof label if role == "peak_summer_2026" & value == r(max), local(f11) clean
display "peak_summer_2026_hour = `f11'"
