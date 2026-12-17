* Reprint the figures of question q1026 of chain 920 from q1026.csv (Stata; not run here).
* In EIA's list of generator owners of October 2026, which company owns the most generating capacity, and how much?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1026.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
