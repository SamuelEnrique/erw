* Reprint the figures of question q141 of chain 920 from q141.csv (Stata; not run here).
* How much oil is in the country's emergency reserve now, against five years ago and against its fullest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q141.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = now; expected 267072.0
quietly summarize value if role == "now"
assert r(N) == 1
scalar f1 = r(mean)
display "now = " %20.6f f1
* f2 = end20; expected 638085.0
quietly summarize value if role == "end20"
assert r(N) == 1
scalar f2 = r(mean)
display "end20 = " %20.6f f2
* f3 = pct20; expected -58.14476127788617
scalar f3 = (f1/f2-1)*100
display "pct20 = " %20.6f f3
* f4 = peak; expected 726617.0
quietly summarize value if role == "all"
scalar f4 = r(max)
display "peak = " %20.6f f4
* f5 = peak_week; expected 2010-01-01
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f5) clean
display "peak_week = `f5'"
* f6 = now_of_peak; expected 36.75553971349418
scalar f6 = f1/f4*100
display "now_of_peak = " %20.6f f6
* f7 = low; expected 267072.0
quietly summarize value if role == "since21"
scalar f7 = r(min)
display "low = " %20.6f f7
* f8 = low_week; expected 2026-12-04
quietly summarize value if role == "since21"
levelsof label if role == "since21" & value == r(min), local(f8) clean
display "low_week = `f8'"
* f9 = since_low; expected 0.0
scalar f9 = (f1/f7-1)*100
display "since_low = " %20.6f f9
