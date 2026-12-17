* Reprint the figures of question q1307 of chain 920 from q1307.csv (Stata; not run here).
* In how many of the 48 contiguous states were January to September 2026 drier than NOAA's 20th-century average for those months?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1307.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
