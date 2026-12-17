* Reprint the figures of question q906 of chain 920 from q906.csv (Stata; not run here).
* How far below what it could give did Texas's wind run in the first half of December 2026, against October and November?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q906.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
