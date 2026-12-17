* Reprint the figures of question q411 of chain 920 from q411.csv (Stata; not run here).
* How many times did a US nuclear plant report an event to the regulator this year, and how many of them were a reactor shutting down?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q411.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_reports; expected 25.0
quietly summarize value if role == "all"
scalar f1 = r(N)
display "n_reports = " %20.6f f1
* f2 = n_scram; expected 7.0
quietly summarize value if role == "scram"
scalar f2 = r(N)
display "n_scram = " %20.6f f2
