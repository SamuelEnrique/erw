* Reprint the figures of question q792 of chain 920 from q792.csv (Stata; not run here).
* How many applications to export liquefied natural gas did the Department of Energy receive in 2026, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q792.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
