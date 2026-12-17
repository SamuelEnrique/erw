* Reprint the figures of question q753 of chain 920 from q753.csv (Stata; not run here).
* In which window of the day did power cost most in winter, against summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q753.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
