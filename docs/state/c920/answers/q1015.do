* Reprint the figures of question q1015 of chain 920 from q1015.csv (Stata; not run here).
* How many megawatts of American generators were retired in 2025, against each year held, and which fuel lost the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1015.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
