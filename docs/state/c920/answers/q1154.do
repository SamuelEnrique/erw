* Reprint the figures of question q1154 of chain 920 from q1154.csv (Stata; not run here).
* Which of America's grids have called alerts in December, January and February, and on how many winter days since 1998?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1154.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
