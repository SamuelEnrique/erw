* Reprint the figures of question q1147 of chain 920 from q1147.csv (Stata; not run here).
* From which countries did America's reactor owners buy their uranium in 2025, and how much from Russia against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1147.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
