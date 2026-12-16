* Reprint the figures of question q882 of chain 920 from q882.csv (Stata; not run here).
* How much wind and solar power does ERCOT's latest forecast expect in the days before Christmas, against the first half of December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q882.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
