* Reprint the figures of question q74 of chain 920 from q74.csv (Stata; not run here).
* How much new solar was switched on in 2026, against 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q74.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sol26_mw; expected 20538.7
quietly summarize value if role == "sol26"
scalar f1 = r(sum)
display "sol26_mw = " %20.6f f1
* f2 = sol25_mw; expected 21311.6
quietly summarize value if role == "sol25"
scalar f2 = r(sum)
display "sol25_mw = " %20.6f f2
* f3 = sol_pct; expected -3.626663413352338
scalar f3 = (f1/f2-1)*100
display "sol_pct = " %20.6f f3
* f4 = sol26_units; expected 388.0
quietly summarize value if role == "sol26"
scalar f4 = r(N)
display "sol26_units = " %20.6f f4
* f5 = sol25_units; expected 497.0
quietly summarize value if role == "sol25"
scalar f5 = r(N)
display "sol25_units = " %20.6f f5
