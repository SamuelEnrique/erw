* Reprint the figures of question q803 of chain 920 from q803.csv (Stata; not run here).
* How much coal did America's power plants take in during the newest year held, against ten years before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q803.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
