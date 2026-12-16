* Reprint the figures of question q898 of chain 920 from q898.csv (Stata; not run here).
* How fast do America's utilities expect their peak demand to grow from 2026 to 2027, and which expect the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q898.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
