* Reprint the figures of question q1127 of chain 920 from q1127.csv (Stata; not run here).
* In which year did the NRC renew the most reactor operating licences, and how many renewals did it issue from 1977 to April 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1127.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
