* Reprint the figures of question q751 of chain 920 from q751.csv (Stata; not run here).
* Which weather station among those the grids are measured by recorded the lowest temperature on 24 December 2022, and in which grid?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q751.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
