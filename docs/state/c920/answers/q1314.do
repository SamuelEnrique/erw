* Reprint the figures of question q1314 of chain 920 from q1314.csv (Stata; not run here).
* In how many states was coal mined in 2024, against 2001, and which states stopped?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1314.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
