* Reprint the figures of question q1470 of chain 920 from q1470.csv (Stata; not run here).
* In which year did the most MW withdraw from the CAISO, ERCOT and SPP queues, and how much withdrew in 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1470.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
