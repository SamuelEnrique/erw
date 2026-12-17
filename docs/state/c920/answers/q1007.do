* Reprint the figures of question q1007 of chain 920 from q1007.csv (Stata; not run here).
* Which offshore lease produced the most oil from January to June 2026, and what share of all federal offshore oil was that?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1007.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
