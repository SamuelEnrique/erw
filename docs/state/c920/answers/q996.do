* Reprint the figures of question q996 of chain 920 from q996.csv (Stata; not run here).
* Did America's electric and gas utilities produce more from January to September 2026 than in the same months of any year held, by the Federal Reserve's index?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q996.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
