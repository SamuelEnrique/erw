* Reprint the figures of question q1067 of chain 920 from q1067.csv (Stata; not run here).
* In the US solar facilities database of October 2026, which state holds the most large-scale solar capacity, and how many facilities are of 100 MW or more?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1067.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
