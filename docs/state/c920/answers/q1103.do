* Reprint the figures of question q1103 of chain 920 from q1103.csv (Stata; not run here).
* What was the coldest hour recorded at the airport stations the grids are measured by from 1 January to 6 November 2026, and where, against the coldest of each year since 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1103.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
