* Reprint the figures of question q791 of chain 920 from q791.csv (Stata; not run here).
* In which grid did congestion add the most to the price of power in December 2025, against its average month?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q791.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
