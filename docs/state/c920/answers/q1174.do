* Reprint the figures of question q1174 of chain 920 from q1174.csv (Stata; not run here).
* Among America's hydropower dams relicensed from 2001 to 2025, how long did a new licence take, from application to issue?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1174.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
