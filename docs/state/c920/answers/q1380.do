* Reprint the figures of question q1380 of chain 920 from q1380.csv (Stata; not run here).
* In how many European Union countries did homes use less electricity in 2024 than in 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1380.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
