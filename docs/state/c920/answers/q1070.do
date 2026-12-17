* Reprint the figures of question q1070 of chain 920 from q1070.csv (Stata; not run here).
* How many acres of ocean are under offshore wind lease in BOEM's list of October 2026, and off which state the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1070.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
