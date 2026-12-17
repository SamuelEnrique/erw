* Reprint the figures of question q1133 of chain 920 from q1133.csv (Stata; not run here).
* How many of America's utilities own or operate transmission, by kind of owner, in EIA's list of October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1133.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
