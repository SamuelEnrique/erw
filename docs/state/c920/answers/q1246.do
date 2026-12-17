* Reprint the figures of question q1246 of chain 920 from q1246.csv (Stata; not run here).
* How much did America spend building power plants and power lines in August 2026, against August 2019, and which part of it grew the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1246.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
