* Reprint the figures of question q1175 of chain 920 from q1175.csv (Stata; not run here).
* Which of America's transit agencies used the most electricity in 2025, and how much did all of them use, against 2022?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1175.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
