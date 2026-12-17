* Reprint the figures of question q1150 of chain 920 from q1150.csv (Stata; not run here).
* In which region of America did wind contracts, and solar contracts, sign at the lowest price in the newest years held (2023 to June 2025)?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1150.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
