* Reprint the figures of question q1442 of chain 920 from q1442.csv (Stata; not run here).
* In how many European Union countries did all crude oil imports come from a single origin (an index of 1) in 2024, against 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1442.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
