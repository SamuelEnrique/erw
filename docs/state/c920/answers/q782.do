* Reprint the figures of question q782 of chain 920 from q782.csv (Stata; not run here).
* On the shortest days of the year, at what hour do California's batteries send out the most power, against the longest days?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q782.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
