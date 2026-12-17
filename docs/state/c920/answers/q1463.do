* Reprint the figures of question q1463 of chain 920 from q1463.csv (Stata; not run here).
* How much wind power did SPP's grid curtail from 1 to 14 December 2026, against the same days of each year from 2014?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1463.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
