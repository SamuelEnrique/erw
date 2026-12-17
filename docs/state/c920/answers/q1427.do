* Reprint the figures of question q1427 of chain 920 from q1427.csv (Stata; not run here).
* In how many European Union countries did industry use less electricity in 2024 than in 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1427.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
