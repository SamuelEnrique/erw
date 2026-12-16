* Reprint the figures of question q899 of chain 920 from q899.csv (Stata; not run here).
* What did a California low-carbon fuel credit sell for in November 2026, against a year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q899.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
