* Reprint the figures of question q1486 of chain 920 from q1486.csv (Stata; not run here).
* Which of the seven ISO grids had the lowest CO2 per MWh consumed in November 2026, and which fell the most since November 2018?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1486.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
