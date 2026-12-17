* Reprint the figures of question q1021 of chain 920 from q1021.csv (Stata; not run here).
* How high did Lake Mead stand on 22 October 2026, the newest day held, against the same day of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1021.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
