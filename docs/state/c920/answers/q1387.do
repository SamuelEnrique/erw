* Reprint the figures of question q1387 of chain 920 from q1387.csv (Stata; not run here).
* In how many states (DC counted) did homes buy more electricity in January 2026 than in any January from 2001 to 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1387.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
