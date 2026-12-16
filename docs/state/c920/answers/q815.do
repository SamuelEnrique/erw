* Reprint the figures of question q815 of chain 920 from q815.csv (Stata; not run here).
* What is the oldest generator still running in America, and how old is the typical one?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q815.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
