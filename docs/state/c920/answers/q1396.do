* Reprint the figures of question q1396 of chain 920 from q1396.csv (Stata; not run here).
* In how many states did more generating capacity begin operating from January to November 2026 than in all of 2025, in EIA's list of December 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1396.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
