* Reprint the figures of question q1034 of chain 920 from q1034.csv (Stata; not run here).
* How much natural gas did America's power plants burn in the weeks of June to August 2026, against the same weeks of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1034.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
