* Reprint the figures of question q1488 of chain 920 from q1488.csv (Stata; not run here).
* Which balancing authorities took the largest share of the power they used from their neighbours from 1 to 14 December 2026, against the same days of 2025?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q1488.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
