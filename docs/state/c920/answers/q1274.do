* Reprint the figures of question q1274 of chain 920 from q1274.csv (Stata; not run here).
* How large was the average large solar farm that entered service in 2025, against one of 2015, in the US solar facilities database of October 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1274.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
