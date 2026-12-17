* Reprint the figures of question q1460 of chain 920 from q1460.csv (Stata; not run here).
* How much energy did California's batteries give to the grid from 1 September to 30 November 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1460.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
