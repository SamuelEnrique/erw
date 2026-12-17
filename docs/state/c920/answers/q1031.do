* Reprint the figures of question q1031 of chain 920 from q1031.csv (Stata; not run here).
* In EIA's list of biofuel plants of October 2026, how much renewable diesel can the plants make, against ethanol and biodiesel?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1031.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
