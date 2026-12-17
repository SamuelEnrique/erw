* Reprint the figures of question q1446 of chain 920 from q1446.csv (Stata; not run here).
* What share of the major power producers' de-rated capacity was in Scotland in 2025, against 1999, and in which year did each country last hold coal-fired capacity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1446.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
