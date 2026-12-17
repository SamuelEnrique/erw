* Reprint the figures of question q1310 of chain 920 from q1310.csv (Stata; not run here).
* For how many hours from 1 January to 22 October 2026 did Ontario use more than 20,000 MW, against the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1310.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
