* Reprint the figures of question q1452 of chain 920 from q1452.csv (Stata; not run here).
* What share of the electricity America's utilities disposed of was lost in 2025, against 2015, and in which states the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1452.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
