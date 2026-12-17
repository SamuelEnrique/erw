* Reprint the figures of question q1366 of chain 920 from q1366.csv (Stata; not run here).
* At how many of the grid operators EIA reports was Christmas Day the least-used day of December, in each year from 2019 to 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1366.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
