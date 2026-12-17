* Reprint the figures of question q1485 of chain 920 from q1485.csv (Stata; not run here).
* What share of the CO2 from the lower 48's power generation came from coal from 1 January to 17 November 2026, against the same days of each year from 2019?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q1485.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
