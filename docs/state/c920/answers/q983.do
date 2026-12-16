* Reprint the figures of question q983 of chain 920 from q983.csv (Stata; not run here).
* How many disasters did the federal government declare from 1 January to 17 October 2026, against the same span of each year held, and for what kind of event most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q983.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
