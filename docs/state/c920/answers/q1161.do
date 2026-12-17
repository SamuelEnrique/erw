* Reprint the figures of question q1161 of chain 920 from q1161.csv (Stata; not run here).
* In which of America's grids did a cold winter day add more electricity use than a hot summer day, in 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1161.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
