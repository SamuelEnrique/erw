* Reprint the figures of question q939 of chain 920 from q939.csv (Stata; not run here).
* In which region does the government's 2026 outlook expect the price of electricity to rise the most by 2030?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q939.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
