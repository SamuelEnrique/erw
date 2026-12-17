* Reprint the figures of question q1453 of chain 920 from q1453.csv (Stata; not run here).
* How much did America's data processing and hosting firms take in during the last quarter of 2024, against its electric power firms, and against the same quarter of 2014?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1453.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
