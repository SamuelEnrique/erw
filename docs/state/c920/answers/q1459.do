* Reprint the figures of question q1459 of chain 920 from q1459.csv (Stata; not run here).
* What was the CO2 per MWh of the lower 48's generation from 1 to 29 November 2026, against the same days of each year from 2018?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1459.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
