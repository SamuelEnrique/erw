* Reprint the figures of question q1173 of chain 920 from q1173.csv (Stata; not run here).
* In which states did power plants pay the most and the least for delivered coal in 2025, and how much did the US price change since 2000?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1173.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
