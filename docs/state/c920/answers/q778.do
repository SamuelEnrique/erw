* Reprint the figures of question q778 of chain 920 from q778.csv (Stata; not run here).
* Which state is home to the most of the energy companies the ERW lists, and of what kind are they?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q778.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
