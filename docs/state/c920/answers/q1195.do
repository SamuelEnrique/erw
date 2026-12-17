* Reprint the figures of question q1195 of chain 920 from q1195.csv (Stata; not run here).
* How much natural gas did America's pipelines burn to move gas in 2025, against 2015?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1195.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
