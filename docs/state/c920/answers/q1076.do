* Reprint the figures of question q1076 of chain 920 from q1076.csv (Stata; not run here).
* What was the strongest earthquake in the oil fields of Texas and Oklahoma from 1 January to 21 October 2026, against each year's strongest since 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1076.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
