* Reprint the figures of question q763 of chain 920 from q763.csv (Stata; not run here).
* In the winter events the ERW lists, which pair of grids carried the most power between them?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q763.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
