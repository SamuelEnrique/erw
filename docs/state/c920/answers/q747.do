* Reprint the figures of question q747 of chain 920 from q747.csv (Stata; not run here).
* Which pieces of the big grids peak in winter rather than in summer, in 2021 and in 2022?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q747.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
