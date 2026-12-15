* Reprint the figures of question q199 of chain 920 from q199.csv (Stata; not run here).
* Is any new nuclear reactor planned to switch on in the US?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q199.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_planned; expected 5.0
quietly summarize value if role == "planned"
scalar f1 = r(N)
display "n_planned = " %20.6f f1
* f2 = mw_planned; expected 4968.0
quietly summarize value if role == "planned"
scalar f2 = r(sum)
display "mw_planned = " %20.6f f2
* f3 = n_back; expected 2.0
quietly summarize value if role == "not_running"
scalar f3 = r(N)
display "n_back = " %20.6f f3
* f4 = mw_back; expected 1792.6
quietly summarize value if role == "not_running"
scalar f4 = r(sum)
display "mw_back = " %20.6f f4
