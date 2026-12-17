* Reprint the figures of question q913 of chain 920 from q913.csv (Stata; not run here).
* Did SPP buy more power a day ahead in the first half of December 2026 than in the same days of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q913.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
