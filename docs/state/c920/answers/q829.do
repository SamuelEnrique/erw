* Reprint the figures of question q829 of chain 920 from q829.csv (Stata; not run here).
* Which pair of neighbouring grids traded the most power in November 2026, and how did it compare with November 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q829.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
