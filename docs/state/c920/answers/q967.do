* Reprint the figures of question q967 of chain 920 from q967.csv (Stata; not run here).
* Did the US make more fuel ethanol from January to July 2026 than in the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q967.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
