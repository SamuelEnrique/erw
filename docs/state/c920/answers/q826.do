* Reprint the figures of question q826 of chain 920 from q826.csv (Stata; not run here).
* How many California low-carbon fuel credits changed hands in 2026 so far, and at what average price, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q826.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
