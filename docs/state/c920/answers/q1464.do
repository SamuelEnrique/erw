* Reprint the figures of question q1464 of chain 920 from q1464.csv (Stata; not run here).
* How much energy did ERCOT's batteries discharge from 1 to 14 December 2026, against the same days of 2024 and 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1464.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
