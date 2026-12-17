* Reprint the figures of question q1255 of chain 920 from q1255.csv (Stata; not run here).
* How much gas did Britain bring in by ship as LNG in April to June 2026, against the same quarter of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1255.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
