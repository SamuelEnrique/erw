* Reprint the figures of question q934 of chain 920 from q934.csv (Stata; not run here).
* By the national lab's estimate, how much cheaper will a new grid battery be to build in 2030 than in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q934.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
