* Reprint the figures of question q1081 of chain 920 from q1081.csv (Stata; not run here).
* How many quarter-hours from 1 October to 15 December 2026 did real-time power at each of Texas's hubs sell above USD 1,000 a MWh, and which month had the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1081.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
