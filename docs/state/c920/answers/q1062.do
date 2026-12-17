* Reprint the figures of question q1062 of chain 920 from q1062.csv (Stata; not run here).
* How low did Lake Powell fall at its lowest from 1 January to 21 October 2026, against each year's lowest since it first filled?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1062.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
