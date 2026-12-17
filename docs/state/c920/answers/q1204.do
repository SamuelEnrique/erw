* Reprint the figures of question q1204 of chain 920 from q1204.csv (Stata; not run here).
* How much wood and other plant fuel did Britain's power stations burn in 2025, against 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1204.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
