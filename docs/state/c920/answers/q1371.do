* Reprint the figures of question q1371 of chain 920 from q1371.csv (Stata; not run here).
* In how many of the 48 contiguous states were January to September 2026 warmer than the 20th-century average of those months, against the same months of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1371.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
