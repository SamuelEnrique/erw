* Reprint the figures of question q783 of chain 920 from q783.csv (Stata; not run here).
* In the weeks around the shortest day, how much more of Texas's power comes from the wind than from the sun, against the weeks around the longest day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q783.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
