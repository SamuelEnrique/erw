* Reprint the figures of question q1183 of chain 920 from q1183.csv (Stata; not run here).
* How hard did America's combined-cycle gas plants run in 2025 against its coal plants, and in which year since 2015 did the gap open widest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1183.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
