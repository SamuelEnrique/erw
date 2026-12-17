* Reprint the figures of question q1306 of chain 920 from q1306.csv (Stata; not run here).
* In how many of the 48 contiguous states were January to September 2026 warmer than NOAA's 20th-century average for those months, and by how much across the lower 48?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1306.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
