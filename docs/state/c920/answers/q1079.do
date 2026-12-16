* Reprint the figures of question q1079 of chain 920 from q1079.csv (Stata; not run here).
* How much of Estonia's electricity came from oil shale from January to August 2026, against the same months of each year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1079.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
