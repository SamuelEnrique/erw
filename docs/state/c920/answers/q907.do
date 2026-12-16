* Reprint the figures of question q907 of chain 920 from q907.csv (Stata; not run here).
* Which transmission limit bound for the most hours in the first half of December 2026, in California's market and in SPP's?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q907.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
