* Reprint the figures of question q1479 of chain 920 from q1479.csv (Stata; not run here).
* How did the price of lignite, subbituminous and bituminous coal change from 2014 to 2024?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1479.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
