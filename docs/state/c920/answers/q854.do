* Reprint the figures of question q854 of chain 920 from q854.csv (Stata; not run here).
* How many MW of each kind asked to connect to the central plains grid in 2026, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q854.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
