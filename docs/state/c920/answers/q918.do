* Reprint the figures of question q918 of chain 920 from q918.csv (Stata; not run here).
* How fast did the country draw natural gas from storage in the last weeks of November 2026, against the same weeks of the years held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q918.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
