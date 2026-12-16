* Reprint the figures of question q880 of chain 920 from q880.csv (Stata; not run here).
* How much did the listed utilities spend on new plant and wires in the latest quarter held, against the same quarter a year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q880.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
