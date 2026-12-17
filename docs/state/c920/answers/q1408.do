* Reprint the figures of question q1408 of chain 920 from q1408.csv (Stata; not run here).
* In how many of the months from January to June 2026 did federal leases in the Gulf produce more oil than in any month from 1996 to 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1408.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
