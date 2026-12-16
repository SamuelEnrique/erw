* Reprint the figures of question q836 of chain 920 from q836.csv (Stata; not run here).
* Which grid's own day-ahead forecast of demand missed by the most in the first days of December 2026, and was it further off than in the same days of 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q836.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
