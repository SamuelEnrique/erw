* Reprint the figures of question q694 of chain 920 from q694.csv (Stata; not run here).
* Which balancing area made the most electricity in the newest year held, and which grew the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q694.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_2025; expected eia923:PJM
quietly summarize value if role == "g25"
levelsof label if role == "g25" & value == r(max), local(f1) clean
display "top_2025 = `f1'"
* f2 = top_2025_mwh; expected 879123805.594
quietly summarize value if role == "g25"
scalar f2 = r(max)
display "top_2025_mwh = " %20.6f f2
* f3 = authorities_2025; expected 66.0
quietly summarize value if role == "g25"
scalar f3 = r(N)
display "authorities_2025 = " %20.6f f3
* f4 = none_2025_mwh; expected 16133258.442
quietly summarize value if role == "none25"
scalar f4 = r(sum)
display "none_2025_mwh = " %20.6f f4
* f5 = us_2025_mwh; expected 4425028523.738
quietly summarize value if role == "all25"
scalar f5 = r(sum)
display "us_2025_mwh = " %20.6f f5
