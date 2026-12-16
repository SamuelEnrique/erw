* Reprint the figures of question q910 of chain 920 from q910.csv (Stata; not run here).
* Which grid sent the most power to its neighbours in the first half of December 2026, and which took the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q910.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
