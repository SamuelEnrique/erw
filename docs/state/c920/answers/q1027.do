* Reprint the figures of question q1027 of chain 920 from q1027.csv (Stata; not run here).
* In the NRC's list of power reactors of October 2026, which reactor's operating licence ends soonest, and how many end before 2035?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q1027.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
