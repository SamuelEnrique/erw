* Reprint the figures of question q1123 of chain 920 from q1123.csv (Stata; not run here).
* In which hour of the day did the central plains' grid (SPP) buy the most regulation-up reserve on average in September 2026, against September 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1123.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
