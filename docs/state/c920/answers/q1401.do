* Reprint the figures of question q1401 of chain 920 from q1401.csv (Stata; not run here).
* In how many of the 48 contiguous states was a tenth or more of the land in drought (moderate or worse) on the map of 20 October 2026, against the map nearest the same day of each year from 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1401.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
