* Reprint the figures of question q1049 of chain 920 from q1049.csv (Stata; not run here).
* How many acres of federal land were under oil and gas lease in the newest fiscal year held, against 2000?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1049.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
