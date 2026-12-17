* Reprint the figures of question q1068 of chain 920 from q1068.csv (Stata; not run here).
* In ORNL's list of hydropower plants of October 2026, which state holds the most hydropower capacity, and what share of the country's?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1068.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
