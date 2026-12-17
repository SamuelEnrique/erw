* Reprint the figures of question q966 of chain 920 from q966.csv (Stata; not run here).
* Did the US make more natural gas liquids from January to July 2026 than in the same months of any year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q966.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
