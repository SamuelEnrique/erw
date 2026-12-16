* Reprint the figures of question q979 of chain 920 from q979.csv (Stata; not run here).
* How much of Northern Ireland's electricity came from the wind from January to June 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q979.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
