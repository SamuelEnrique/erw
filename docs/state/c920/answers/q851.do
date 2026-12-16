* Reprint the figures of question q851 of chain 920 from q851.csv (Stata; not run here).
* How much carbon dioxide did the lower 48's power plants give off in the first two weeks of December 2026, against the same days of 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q851.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
