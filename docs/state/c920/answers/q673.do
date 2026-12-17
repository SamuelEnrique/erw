* Reprint the figures of question q673 of chain 920 from q673.csv (Stata; not run here).
* Between which two American grids did the most power flow in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q673.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_net_mwh; expected -21954984.0
quietly summarize value if role == "t"
scalar f1 = r(sum)
display "top_net_mwh = " %20.6f f1
