* Reprint the figures of question q1134 of chain 920 from q1134.csv (Stata; not run here).
* How many acres of federal land in California are authorized for solar, against wind, in BLM's list of October 2026, and how many acres are pending?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1134.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
