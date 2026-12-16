* Reprint the figures of question q853 of chain 920 from q853.csv (Stata; not run here).
* How many MW of batteries, solar, wind and gas asked to connect to Texas's grid in 2026, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q853.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
