* Reprint the figures of question q758 of chain 920 from q758.csv (Stata; not run here).
* How much storage was waiting in each grid operator's queue at the newest snapshot, against a year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q758.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
