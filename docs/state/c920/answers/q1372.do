* Reprint the figures of question q1372 of chain 920 from q1372.csv (Stata; not run here).
* In how many of the 48 contiguous states did homes need more cooling from 1 January to 21 October 2026 than in the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1372.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
