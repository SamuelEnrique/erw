* Reprint the figures of question q890 of chain 920 from q890.csv (Stata; not run here).
* How much power plant capacity was out of service in the first half of December 2026, against the same days of 2025, and of which fuel?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q890.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
