* Reprint the figures of question q642 of chain 920 from q642.csv (Stata; not run here).
* In the coldest week of last winter, how much more natural gas did the country use than in an ordinary week of that winter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q642.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = winter_weeks; expected 13.0
quietly summarize value if role == "win"
scalar f1 = r(N)
display "winter_weeks = " %20.6f f1
* f2 = largest_week; expected 2026-01-30
quietly summarize value if role == "win"
levelsof label if role == "win" & value == r(min), local(f2) clean
display "largest_week = `f2'"
* f3 = largest_change_bcf; expected -359.0
quietly summarize value if role == "win"
scalar f3 = r(min)
display "largest_change_bcf = " %20.6f f3
* f4 = largest_withdrawal_bcf; expected 359.0
scalar f4 = f3*-1
display "largest_withdrawal_bcf = " %20.6f f4
* f5 = consumption_mmcf_2025_01; expected 3921586.0
quietly summarize value if role == "c2025"
assert r(N) == 1
scalar f5 = r(mean)
display "consumption_mmcf_2025_01 = " %20.6f f5
* f6 = consumption_mmcf_2026_01; expected 3789096.0
quietly summarize value if role == "c2026"
assert r(N) == 1
scalar f6 = r(mean)
display "consumption_mmcf_2026_01 = " %20.6f f6
* f7 = record_week; expected 2018-01-05
quietly summarize value if role == "rec"
levelsof label if role == "rec" & value == r(min), local(f7) clean
display "record_week = `f7'"
* f8 = record_change_bcf; expected -359.0
quietly summarize value if role == "rec"
scalar f8 = r(min)
display "record_change_bcf = " %20.6f f8
* f9 = record_withdrawal_bcf; expected 359.0
scalar f9 = f8*-1
display "record_withdrawal_bcf = " %20.6f f9
