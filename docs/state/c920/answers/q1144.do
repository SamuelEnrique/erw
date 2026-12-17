* Reprint the figures of question q1144 of chain 920 from q1144.csv (Stata; not run here).
* How much natural gas did America's homes burn in 2025, against its power plants, and in which year did power plants first burn more than homes?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1144.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
