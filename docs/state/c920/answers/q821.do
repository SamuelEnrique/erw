* Reprint the figures of question q821 of chain 920 from q821.csv (Stata; not run here).
* What did a gallon of jet fuel cost on the Gulf Coast in the first weeks of December 2026, before the holiday flights, against the same weeks of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q821.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
