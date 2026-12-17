* Reprint the figures of question q1300 of chain 920 from q1300.csv (Stata; not run here).
* How much of Ontario's electricity came from wind from 1 January to 22 October 2026, against the same days of each year from 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1300.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
