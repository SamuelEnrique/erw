* Reprint the figures of question q1131 of chain 920 from q1131.csv (Stata; not run here).
* What kind of cooling did the cooling systems that entered service since 2010 use, against those from before 1980, in EIA's list of October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1131.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
