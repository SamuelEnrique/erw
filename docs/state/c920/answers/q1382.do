* Reprint the figures of question q1382 of chain 920 from q1382.csv (Stata; not run here).
* In how many of the 48 contiguous states was January 2026 colder than the 20th-century average January, against January 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1382.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
