* Reprint the figures of question q1090 of chain 920 from q1090.csv (Stata; not run here).
* Which is America's largest oil refinery on 1 January 2026, and what share of the country's capacity is it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1090.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
