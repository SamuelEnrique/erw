* Reprint the figures of question q1192 of chain 920 from q1192.csv (Stata; not run here).
* How much natural gas liquid did America's processing plants take out of each unit of gas processed in 2025, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1192.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
