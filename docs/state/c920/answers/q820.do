* Reprint the figures of question q820 of chain 920 from q820.csv (Stata; not run here).
* In which month of 2026 did Texas hold back the most wind and solar power it could have made?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q820.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
