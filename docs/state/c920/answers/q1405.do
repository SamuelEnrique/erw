* Reprint the figures of question q1405 of chain 920 from q1405.csv (Stata; not run here).
* At how many of the 8 river gauges below large hydropower dams did the river run lower, on average, from 1 January to 21 October 2026 than the median of the same days of 2015 to 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1405.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
