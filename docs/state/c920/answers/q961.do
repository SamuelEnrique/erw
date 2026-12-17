* Reprint the figures of question q961 of chain 920 from q961.csv (Stata; not run here).
* What share of the crude oil the US imported from January to September 2026 came from Canada, against the same months of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q961.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
