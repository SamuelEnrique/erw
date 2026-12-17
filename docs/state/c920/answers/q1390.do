* Reprint the figures of question q1390 of chain 920 from q1390.csv (Stata; not run here).
* In how many states did power plants hold less coal at the end of July 2026 than at the end of July 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1390.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
