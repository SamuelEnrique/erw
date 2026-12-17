* Reprint the figures of question q1087 of chain 920 from q1087.csv (Stata; not run here).
* Which company added the most battery power to America's grids from August to October 2026, and how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1087.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
