* Reprint the figures of question q796 of chain 920 from q796.csv (Stata; not run here).
* In the ERW's map of the grids, which grid has the most links to others, and how many?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q796.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
