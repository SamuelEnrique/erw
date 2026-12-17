* Reprint the figures of question q840 of chain 920 from q840.csv (Stata; not run here).
* How cold was the coldest hour of the first two weeks of December 2026 at the airports beside each grid, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q840.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
