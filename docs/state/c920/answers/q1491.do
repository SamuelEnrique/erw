* Reprint the figures of question q1491 of chain 920 from q1491.csv (Stata; not run here).
* Which states spent the most and the least on energy for each resident in 2024?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1491.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
