* Reprint the figures of question q937 of chain 920 from q937.csv (Stata; not run here).
* What share of the country's power does the government's 2026 outlook expect the sun to supply in 2030, against 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q937.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
