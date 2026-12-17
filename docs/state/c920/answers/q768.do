* Reprint the figures of question q768 of chain 920 from q768.csv (Stata; not run here).
* For which grids do EIA's hourly figures, added up over a year, differ most from their annual totals?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q768.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
