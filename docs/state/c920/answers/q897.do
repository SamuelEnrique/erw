* Reprint the figures of question q897 of chain 920 from q897.csv (Stata; not run here).
* What reserve margin does ERCOT's latest report expect for summer 2027, against summer 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q897.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
