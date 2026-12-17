* Reprint the figures of question q1449 of chain 920 from q1449.csv (Stata; not run here).
* With electricity's emissions given to the sectors that use it, which sector's greenhouse gas fell the most from 2005 to 2022: homes, businesses, industry, transport or farming?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1449.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
