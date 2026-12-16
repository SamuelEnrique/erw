* Reprint the figures of question q788 of chain 920 from q788.csv (Stata; not run here).
* In Texas, which months hold the peaks that set big users' transmission bills, and has a winter month ever held one?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q788.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
