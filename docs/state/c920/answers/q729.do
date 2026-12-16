* Reprint the figures of question q729 of chain 920 from q729.csv (Stata; not run here).
* Which grid has gained the most nuclear capacity from uprates and restarts since 2015?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q729.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_grids_2015_mw; expected 101207.2
quietly summarize value if role == "c2015"
scalar f1 = r(sum)
display "us_grids_2015_mw = " %20.6f f1
* f2 = us_grids_2025_mw; expected 99219.8
quietly summarize value if role == "c2025"
scalar f2 = r(sum)
display "us_grids_2025_mw = " %20.6f f2
