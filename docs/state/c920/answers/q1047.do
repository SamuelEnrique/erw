* Reprint the figures of question q1047 of chain 920 from q1047.csv (Stata; not run here).
* What did America's power plants pay for oil from January to September 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1047.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
