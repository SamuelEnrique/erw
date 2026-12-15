* Reprint the figures of question q200 of chain 920 from q200.csv (Stata; not run here).
* Is natural gas at the main trading hub dearer this December than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q200.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = d26; expected 2.832
quietly summarize value if role == "d26"
scalar f1 = r(mean)
display "d26 = " %20.6f f1
* f2 = d25; expected 4.970000000000001
quietly summarize value if role == "d25"
scalar f2 = r(mean)
display "d25 = " %20.6f f2
* f3 = pct; expected -43.01810865191148
scalar f3 = (f1/f2-1)*100
display "pct = " %20.6f f3
* f4 = n26; expected 5.0
quietly summarize value if role == "d26"
scalar f4 = r(N)
display "n26 = " %20.6f f4
* f5 = n25; expected 5.0
quietly summarize value if role == "d25"
scalar f5 = r(N)
display "n25 = " %20.6f f5
* f6 = max26; expected 3.14
quietly summarize value if role == "d26"
scalar f6 = r(max)
display "max26 = " %20.6f f6
* f7 = max26_at; expected 2026-12-01
quietly summarize value if role == "d26"
levelsof label if role == "d26" & value == r(max), local(f7) clean
display "max26_at = `f7'"
* f8 = m25; expected 4.263809523809524
quietly summarize value if role == "m25"
scalar f8 = r(mean)
display "m25 = " %20.6f f8
* f9 = max_m25; expected 5.19
quietly summarize value if role == "m25"
scalar f9 = r(max)
display "max_m25 = " %20.6f f9
