* Reprint the figures of question q1435 of chain 920 from q1435.csv (Stata; not run here).
* In how many of the UK's regions and nations did renewable capacity at least double from the end of 2015 to the end of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1435.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
