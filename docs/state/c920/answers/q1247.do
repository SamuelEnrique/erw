* Reprint the figures of question q1247 of chain 920 from q1247.csv (Stata; not run here).
* Which is the largest battery in EIA's list of October 2026, and how many hours can it run at full power?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1247.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
