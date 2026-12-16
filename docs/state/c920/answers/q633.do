* Reprint the figures of question q633 of chain 920 from q633.csv (Stata; not run here).
* How much of the UK's electricity came from renewables in the newest quarter held, against the same quarter a year earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q633.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = q2_2026_mwh; expected 38255640.0
quietly summarize value if role == "q26"
assert r(N) == 1
scalar f1 = r(mean)
display "q2_2026_mwh = " %20.6f f1
* f2 = q2_2025_mwh; expected 36421690.0
quietly summarize value if role == "q25"
assert r(N) == 1
scalar f2 = r(mean)
display "q2_2025_mwh = " %20.6f f2
* f3 = pct_q2_2026_on_2025; expected 5.035323731545671
scalar f3 = (f1/f2-1)*100
display "pct_q2_2026_on_2025 = " %20.6f f3
* f4 = max_quarter; expected 2026-01
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f4) clean
display "max_quarter = `f4'"
* f5 = max_quarter_mwh; expected 44054300.0
quietly summarize value if role == "all"
scalar f5 = r(max)
display "max_quarter_mwh = " %20.6f f5
