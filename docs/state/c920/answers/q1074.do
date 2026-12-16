* Reprint the figures of question q1074 of chain 920 from q1074.csv (Stata; not run here).
* To which country did America ship the most liquefied natural gas from January to September 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1074.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
