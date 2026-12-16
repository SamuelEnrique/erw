* Reprint the figures of question q790 of chain 920 from q790.csv (Stata; not run here).
* On which day of 2025 was Texas's reserve power cheapest, and was it a holiday?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q790.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
