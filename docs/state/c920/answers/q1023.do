* Reprint the figures of question q1023 of chain 920 from q1023.csv (Stata; not run here).
* Which American grid made the most more electricity from the wind from 1 January to 30 November 2026 than in the same span of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1023.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
