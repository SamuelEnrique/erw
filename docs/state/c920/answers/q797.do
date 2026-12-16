* Reprint the figures of question q797 of chain 920 from q797.csv (Stata; not run here).
* Which state holds the most of the energy resources the ERW maps, and of which kind are most of them?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q797.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
