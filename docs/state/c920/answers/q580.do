* Reprint the figures of question q580 of chain 920 from q580.csv (Stata; not run here).
* How much power have data centres and other very large users asked the Texas grid for, against a year ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q580.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ercot_mw_statements; expected 35.0
quietly summarize value if role == "mwst"
scalar f1 = r(N)
display "ercot_mw_statements = " %20.6f f1
* f2 = request_stage_statements; expected 4.0
quietly summarize value if role == "rq"
scalar f2 = r(N)
display "request_stage_statements = " %20.6f f2
