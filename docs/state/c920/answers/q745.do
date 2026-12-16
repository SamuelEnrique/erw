* Reprint the figures of question q745 of chain 920 from q745.csv (Stata; not run here).
* On Christmas Day 2020, the first Christmas of the pandemic, which piece of a big grid fell furthest below its December weekdays?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q745.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
