* Reprint the figures of question q955 of chain 920 from q955.csv (Stata; not run here).
* How much coal did America's mines dig in 2026 so far, against the same quarters of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q955.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
