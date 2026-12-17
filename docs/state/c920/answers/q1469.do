* Reprint the figures of question q1469 of chain 920 from q1469.csv (Stata; not run here).
* In how many of EIA's sub-regions did average demand grow 10% or more from 2019 to 2025, and which grew the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1469.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
