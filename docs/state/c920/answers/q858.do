* Reprint the figures of question q858 of chain 920 from q858.csv (Stata; not run here).
* Which place on Texas's grid had the largest evening price premium in November 2026, against October?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q858.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
