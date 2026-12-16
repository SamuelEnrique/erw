* Reprint the figures of question q925 of chain 920 from q925.csv (Stata; not run here).
* How much capacity left Texas's queue to connect to the grid in 2026, without being built, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q925.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
