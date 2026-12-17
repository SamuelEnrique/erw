* Reprint the figures of question q1392 of chain 920 from q1392.csv (Stata; not run here).
* At how many of America's LNG export terminals did shipments from January to September 2026 exceed those of the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1392.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
