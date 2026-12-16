* Reprint the figures of question q773 of chain 920 from q773.csv (Stata; not run here).
* Which week of the year drew the most stories about friction in the energy news, and was any in December?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q773.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
