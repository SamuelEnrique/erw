* Reprint the figures of question q886 of chain 920 from q886.csv (Stata; not run here).
* At what hour of December's evenings did California's batteries give the most power, and how much, against last December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q886.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
