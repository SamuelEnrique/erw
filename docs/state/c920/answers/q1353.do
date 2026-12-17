* Reprint the figures of question q1353 of chain 920 from q1353.csv (Stata; not run here).
* From how many countries did America import crude oil from January to September 2026, against the same months of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1353.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
