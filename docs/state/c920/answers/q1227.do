* Reprint the figures of question q1227 of chain 920 from q1227.csv (Stata; not run here).
* What was the oldest generator America retired in 2025, and how many years had it run?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1227.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
