* Reprint the figures of question q1288 of chain 920 from q1288.csv (Stata; not run here).
* Which city's area used the most more electricity at 6 pm on 1 to 14 December 2026 than at 6 pm on 1 to 14 November 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1288.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
