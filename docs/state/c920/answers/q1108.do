* Reprint the figures of question q1108 of chain 920 from q1108.csv (Stata; not run here).
* Which state's batteries hold the most energy, in EIA's list of October 2026, and how much of it sits beside solar?
* The csv's first 12 lines are its provenance comment; its header is line 13.
import delimited using "q1108.csv", clear varnames(13) rowrange(14) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
