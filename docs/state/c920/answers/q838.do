* Reprint the figures of question q838 of chain 920 from q838.csv (Stata; not run here).
* How much did Texas's reserve price adder add to its real-time power price in 2026 so far, against the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q838.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
