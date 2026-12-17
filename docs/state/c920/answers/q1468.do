* Reprint the figures of question q1468 of chain 920 from q1468.csv (Stata; not run here).
* Which kind of ERCOT resource, solar, wind, storage or gas, earned the lowest real-time price against the hub average from 28 September to 15 December 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1468.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
