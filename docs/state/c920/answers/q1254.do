* Reprint the figures of question q1254 of chain 920 from q1254.csv (Stata; not run here).
* How much of the UK's electricity came from the sun in April to June 2026, against the same quarter of 2016?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1254.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
