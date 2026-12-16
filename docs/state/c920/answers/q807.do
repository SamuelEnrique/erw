* Reprint the figures of question q807 of chain 920 from q807.csv (Stata; not run here).
* Did the extra that Texas pays for power in its peak hours rise or fall in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q807.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
