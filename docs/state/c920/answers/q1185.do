* Reprint the figures of question q1185 of chain 920 from q1185.csv (Stata; not run here).
* How much electricity did Britain's pumped storage put back into the grid in 2025, against the electricity it took to pump, and against 1996?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1185.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
