* Reprint the figures of question q1088 of chain 920 from q1088.csv (Stata; not run here).
* How much electricity did Glen Canyon Dam make in the water year to September 2025, against each water year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1088.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
