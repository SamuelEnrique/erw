* Reprint the figures of question q841 of chain 920 from q841.csv (Stata; not run here).
* Which fuel made the most of the lower 48's electricity in the first two weeks of December 2026, and how did its share compare with September's?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q841.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
