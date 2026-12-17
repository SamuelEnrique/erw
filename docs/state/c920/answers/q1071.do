* Reprint the figures of question q1071 of chain 920 from q1071.csv (Stata; not run here).
* In EIA's list of LNG export terminals of October 2026, which terminal can ship the most, and what share of America's capacity is it?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1071.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
