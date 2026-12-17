* Reprint the figures of question q1406 of chain 920 from q1406.csv (Stata; not run here).
* At how many of the 8 NOAA reference stations near California's and Texas's solar farms was the sunshine (daily solar radiation) from January to September 2026 above that of the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1406.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
