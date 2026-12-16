* Reprint the figures of question q963 of chain 920 from q963.csv (Stata; not run here).
* How much propane did the US send abroad from January to July 2026, against the same months of 2025, and to which country most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q963.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
