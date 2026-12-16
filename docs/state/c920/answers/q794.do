* Reprint the figures of question q794 of chain 920 from q794.csv (Stata; not run here).
* How far apart are the published estimates of what a battery earns in a year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q794.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
