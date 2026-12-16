* Reprint the figures of question q874 of chain 920 from q874.csv (Stata; not run here).
* Did attention to electricity prices rise in the weeks before Thanksgiving 2026, against the same weeks of 2025?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q874.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
