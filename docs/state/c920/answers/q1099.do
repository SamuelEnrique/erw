* Reprint the figures of question q1099 of chain 920 from q1099.csv (Stata; not run here).
* Which Canadian province held the most of Canada's power station capacity in 2025, and how much of it was hydro?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1099.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
