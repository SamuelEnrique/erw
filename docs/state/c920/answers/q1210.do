* Reprint the figures of question q1210 of chain 920 from q1210.csv (Stata; not run here).
* In which state did America's wind farms run hardest in 2025?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1210.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
