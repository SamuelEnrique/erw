* Reprint the figures of question q1214 of chain 920 from q1214.csv (Stata; not run here).
* How much lithium did the world mine in 2025, against 2021?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1214.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
