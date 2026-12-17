* Reprint the figures of question q866 of chain 920 from q866.csv (Stata; not run here).
* How many of America's reactors were running below full power on the latest day held, against the same day of 2025, and which were down?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q866.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
