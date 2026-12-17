* Reprint the figures of question q1293 of chain 920 from q1293.csv (Stata; not run here).
* How much natural gas did the US take from Canada by pipeline from January to September 2026, against what it sent to Canada, and against the same months of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1293.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
