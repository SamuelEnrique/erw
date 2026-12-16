* Reprint the figures of question q936 of chain 920 from q936.csv (Stata; not run here).
* What does the government's 2026 outlook expect a household to pay for a kilowatt-hour in 2030, against 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q936.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
