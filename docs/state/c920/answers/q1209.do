* Reprint the figures of question q1209 of chain 920 from q1209.csv (Stata; not run here).
* Which EU country made the most electricity from coal in 2024, and how much against 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1209.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
