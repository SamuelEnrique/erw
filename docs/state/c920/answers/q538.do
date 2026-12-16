* Reprint the figures of question q538 of chain 920 from q538.csv (Stata; not run here).
* How many offshore wind leases has the government sold, and how many are still held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q538.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = status_active; expected 34.0
quietly summarize value if role == "s_active"
scalar f1 = r(N)
display "status_active = " %20.6f f1
* f2 = status_cancelled; expected 7.0
quietly summarize value if role == "s_cancelled"
scalar f2 = r(N)
display "status_cancelled = " %20.6f f2
* f3 = status_consolidated; expected 2.0
quietly summarize value if role == "s_consolidated"
scalar f3 = r(N)
display "status_consolidated = " %20.6f f3
* f4 = status_expired; expected 2.0
quietly summarize value if role == "s_expired"
scalar f4 = r(N)
display "status_expired = " %20.6f f4
* f5 = status_relinquished; expected 7.0
quietly summarize value if role == "s_relinquished"
scalar f5 = r(N)
display "status_relinquished = " %20.6f f5
* f6 = all; expected 52.0
quietly summarize value if role == "all"
scalar f6 = r(N)
display "all = " %20.6f f6
* f7 = active_wind; expected 33.0
quietly summarize value if role == "active_wind"
scalar f7 = r(N)
display "active_wind = " %20.6f f7
