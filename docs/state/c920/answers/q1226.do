* Reprint the figures of question q1226 of chain 920 from q1226.csv (Stata; not run here).
* On how many days of 2026, to 21 October, was a tenth or more of America's nuclear capacity out of service, against the same days of 2016?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1226.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
