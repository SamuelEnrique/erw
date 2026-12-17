* Reprint the figures of question q1367 of chain 920 from q1367.csv (Stata; not run here).
* At how many of the grid operators EIA reports was Thanksgiving Day 2026 the least-used day of November 2026, against Thanksgiving 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1367.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
