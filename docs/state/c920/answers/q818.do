* Reprint the figures of question q818 of chain 920 from q818.csv (Stata; not run here).
* At what hour did California's demand peak on the shortest day of 2025, against the longest day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q818.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
