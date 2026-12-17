* Reprint the figures of question q1260 of chain 920 from q1260.csv (Stata; not run here).
* How much lignite did Germany mine from January to September 2026, against the same months of 2016?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1260.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
