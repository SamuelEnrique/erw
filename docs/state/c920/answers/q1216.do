* Reprint the figures of question q1216 of chain 920 from q1216.csv (Stata; not run here).
* How much of Austria's electricity came from hydropower in 2024, against 1970?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1216.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
