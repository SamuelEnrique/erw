* Reprint the figures of question q764 of chain 920 from q764.csv (Stata; not run here).
* Which grid trades power with the most neighbours, and how many of its neighbours are across the border in Canada or Mexico?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q764.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
