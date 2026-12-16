* Reprint the figures of question q915 of chain 920 from q915.csv (Stata; not run here).
* Are the funds that trade crude oil futures betting on a higher or a lower price going into 2027, against a year before and every December held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q915.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
