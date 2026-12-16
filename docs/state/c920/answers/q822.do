* Reprint the figures of question q822 of chain 920 from q822.csv (Stata; not run here).
* Are the funds that trade natural gas futures betting on a higher or a lower price going into this winter, against last December and every December held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q822.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
