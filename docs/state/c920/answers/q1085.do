* Reprint the figures of question q1085 of chain 920 from q1085.csv (Stata; not run here).
* How much crude oil did America's refineries run from 1 September to 16 October 2026, against the same weeks of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1085.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
