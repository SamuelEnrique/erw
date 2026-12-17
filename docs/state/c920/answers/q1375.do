* Reprint the figures of question q1375 of chain 920 from q1375.csv (Stata; not run here).
* On how many days from 1 January to 11 December 2026 were 10 or more of America's reactors at zero power, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1375.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
