* Reprint the figures of question q1404 of chain 920 from q1404.csv (Stata; not run here).
* In how many of the years from 2010 to 2025 did Texas record more earthquakes of magnitude 3 or more than Oklahoma, and did it from 1 January to 22 October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1404.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
