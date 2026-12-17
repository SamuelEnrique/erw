* Reprint the figures of question q819 of chain 920 from q819.csv (Stata; not run here).
* In Texas's newest plan of capacity for the winter, how much comes from batteries, against gas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q819.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
