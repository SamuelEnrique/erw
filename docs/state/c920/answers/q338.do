* Reprint the figures of question q338 of chain 920 from q338.csv (Stata; not run here).
* How much of the country's power plant capacity stands idle, on standby or out of service?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q338.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw_OA; expected 7103.4
quietly summarize value if role == "OA"
scalar f1 = r(sum)
display "mw_OA = " %20.6f f1
* f2 = mw_OP; expected 1401542.8
quietly summarize value if role == "OP"
scalar f2 = r(sum)
display "mw_OP = " %20.6f f2
* f3 = mw_OS; expected 10567.7
quietly summarize value if role == "OS"
scalar f3 = r(sum)
display "mw_OS = " %20.6f f3
* f4 = mw_SB; expected 8903.5
quietly summarize value if role == "SB"
scalar f4 = r(sum)
display "mw_SB = " %20.6f f4
* f5 = n_OA; expected 219.0
quietly summarize value if role == "OA"
scalar f5 = r(N)
display "n_OA = " %20.6f f5
* f6 = n_OP; expected 26440.0
quietly summarize value if role == "OP"
scalar f6 = r(N)
display "n_OP = " %20.6f f6
* f7 = n_OS; expected 538.0
quietly summarize value if role == "OS"
scalar f7 = r(N)
display "n_OS = " %20.6f f7
* f8 = n_SB; expected 1583.0
quietly summarize value if role == "SB"
scalar f8 = r(N)
display "n_SB = " %20.6f f8
