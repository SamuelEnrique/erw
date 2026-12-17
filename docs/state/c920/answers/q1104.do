* Reprint the figures of question q1104 of chain 920 from q1104.csv (Stata; not run here).
* How much crude oil did America hold in its tank farms and pipelines at the end of July 2026, against the end of July of each year since 1981?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1104.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
