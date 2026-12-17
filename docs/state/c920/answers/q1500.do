* Reprint the figures of question q1500 of chain 920 from q1500.csv (Stata; not run here).
* In how many states did a single utility serve half or more of the homes in 2025, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1500.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
