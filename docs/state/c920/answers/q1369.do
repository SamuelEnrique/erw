* Reprint the figures of question q1369 of chain 920 from q1369.csv (Stata; not run here).
* At how many utilities with 100,000 customers or more did the average customer go without power for a full day (24 hours) or more in 2024, counting major storms, against 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1369.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
