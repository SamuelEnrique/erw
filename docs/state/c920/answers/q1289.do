* Reprint the figures of question q1289 of chain 920 from q1289.csv (Stata; not run here).
* How many hybrid cars (not plug-in) were registered in America in 2025, against 2020, and against battery-electric cars?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1289.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
