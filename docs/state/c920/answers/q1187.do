* Reprint the figures of question q1187 of chain 920 from q1187.csv (Stata; not run here).
* How much electricity did utilities' efficiency programs save in 2025, against 2015, and what did each MWh saved cost?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1187.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
