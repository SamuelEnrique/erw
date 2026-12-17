* Reprint the figures of question q1151 of chain 920 from q1151.csv (Stata; not run here).
* Which Atlantic storms from 2000 to 2025 lasted the longest, and how long did 2025's longest last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1151.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
