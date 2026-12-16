* Reprint the figures of question q779 of chain 920 from q779.csv (Stata; not run here).
* How many jobs does building a wind farm carry for each MW, against a solar farm, by the JEDI models' multipliers?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q779.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
