* Reprint the figures of question q761 of chain 920 from q761.csv (Stata; not run here).
* On Christmas Day 2019, which grid took in the most power from its neighbours, against its ordinary December weekdays?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q761.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
