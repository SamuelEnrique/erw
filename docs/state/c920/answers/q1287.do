* Reprint the figures of question q1287 of chain 920 from q1287.csv (Stata; not run here).
* In how many states were January to September 2026 warmer than the same months of every year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1287.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
