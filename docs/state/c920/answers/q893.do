* Reprint the figures of question q893 of chain 920 from q893.csv (Stata; not run here).
* Which records did America's grids set in 2026: the most solar, wind and battery power in an hour, and when?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q893.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
