* Reprint the figures of question q948 of chain 920 from q948.csv (Stata; not run here).
* How much of Portugal's electricity came from renewable sources in 2026 so far, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q948.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
