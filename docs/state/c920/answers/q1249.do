* Reprint the figures of question q1249 of chain 920 from q1249.csv (Stata; not run here).
* In which month of 2025 did America's nuclear plants run least hard, and how hard against their best month?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1249.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
