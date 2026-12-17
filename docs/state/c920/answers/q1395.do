* Reprint the figures of question q1395 of chain 920 from q1395.csv (Stata; not run here).
* On how many days from 1 January to 12 December 2026 did California's grid throw away 10,000 MWh or more of solar and wind power, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1395.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
