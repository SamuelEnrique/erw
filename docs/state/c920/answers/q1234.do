* Reprint the figures of question q1234 of chain 920 from q1234.csv (Stata; not run here).
* How much electricity did Canada sell abroad in 2025, against the year it sold the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1234.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
