* Reprint the figures of question q891 of chain 920 from q891.csv (Stata; not run here).
* What did jet fuel and heating oil cost at wholesale in the first days of December 2026, against the same days of 2025, as the holiday flights begin?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q891.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
