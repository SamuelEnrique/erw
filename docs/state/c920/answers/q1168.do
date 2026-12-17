* Reprint the figures of question q1168 of chain 920 from q1168.csv (Stata; not run here).
* How much net-metered capacity did America's businesses have in 2025, against its homes, and which grew faster since 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1168.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
