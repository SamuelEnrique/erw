* Reprint the figures of question q1271 of chain 920 from q1271.csv (Stata; not run here).
* In which state did power plants pay the most for the natural gas delivered to them in 2025, and in which the least?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1271.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
