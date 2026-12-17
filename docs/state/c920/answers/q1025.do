* Reprint the figures of question q1025 of chain 920 from q1025.csv (Stata; not run here).
* What did Texas's grid pay on average for its reserves from January to October 2026, against the same months of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1025.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
