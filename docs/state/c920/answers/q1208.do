* Reprint the figures of question q1208 of chain 920 from q1208.csv (Stata; not run here).
* How much coal did America's power plants receive in 2025, and how much of it came from Wyoming?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1208.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
