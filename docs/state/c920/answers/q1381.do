* Reprint the figures of question q1381 of chain 920 from q1381.csv (Stata; not run here).
* In how many states did NOAA record a winter storm, an ice storm or a blizzard in January 2026, against January 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1381.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
