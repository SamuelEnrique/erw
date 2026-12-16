* Reprint the figures of question q947 of chain 920 from q947.csv (Stata; not run here).
* How much of Italy's electricity came from natural gas in 2026 so far, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q947.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
