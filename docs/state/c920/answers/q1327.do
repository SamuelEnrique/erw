* Reprint the figures of question q1327 of chain 920 from q1327.csv (Stata; not run here).
* In how many states did a single electric emergency cut power to 50,000 customers or more in 2025, against 2016?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1327.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
