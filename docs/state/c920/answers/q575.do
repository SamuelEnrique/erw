* Reprint the figures of question q575 of chain 920 from q575.csv (Stata; not run here).
* Which American utility sold the most electricity in 2025, and how much of the country's total?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q575.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_mwh; expected 129983672.36
quietly summarize value if role == "top"
scalar f1 = r(sum)
display "top_mwh = " %20.6f f1
* f2 = second_mwh; expected 98687113.275
quietly summarize value if role == "second"
scalar f2 = r(sum)
display "second_mwh = " %20.6f f2
* f3 = third_mwh; expected 89298710.24
quietly summarize value if role == "third"
scalar f3 = r(sum)
display "third_mwh = " %20.6f f3
