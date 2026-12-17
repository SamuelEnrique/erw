* Reprint the figures of question q1311 of chain 920 from q1311.csv (Stata; not run here).
* In how many states was wind or solar the largest kind of generating capacity in 2024, against 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1311.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
