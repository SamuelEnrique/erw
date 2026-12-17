* Reprint the figures of question q1130 of chain 920 from q1130.csv (Stata; not run here).
* Which state holds the most uranium mill and in-situ recovery capacity in EIA's list of 2026, and how much of it is operating?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1130.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
