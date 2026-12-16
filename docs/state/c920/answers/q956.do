* Reprint the figures of question q956 of chain 920 from q956.csv (Stata; not run here).
* How many renewable fuel credits were made in 2026 so far, against the same months of 2025, and for which fuel most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q956.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
