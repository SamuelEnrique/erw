* Reprint the figures of question q702 of chain 920 from q702.csv (Stata; not run here).
* In the cold snap at the turn of 2018, what did power cost at the hubs of the Northeast, against the rest of that winter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q702.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
