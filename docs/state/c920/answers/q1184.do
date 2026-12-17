* Reprint the figures of question q1184 of chain 920 from q1184.csv (Stata; not run here).
* What did it cost to run and maintain a nuclear plant for each MWh in 2025, fuel apart, against 2015 and against a gas plant?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1184.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
