* Reprint the figures of question q864 of chain 920 from q864.csv (Stata; not run here).
* Which pair of regions traded the most power with each other in the first half of December 2026, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q864.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
