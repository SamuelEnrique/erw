* Reprint the figures of question q1321 of chain 920 from q1321.csv (Stata; not run here).
* In how many states did low-income homes spend more than a tenth of their income on energy in 2022, in the Department of Energy's LEAD data?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1321.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
