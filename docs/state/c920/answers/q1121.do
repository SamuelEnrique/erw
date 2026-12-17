* Reprint the figures of question q1121 of chain 920 from q1121.csv (Stata; not run here).
* In which months of the year has Texas's grid called on its customers to save power, or declared an emergency, in the notices held from February 2011 to 14 October 2026: winter or summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1121.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
