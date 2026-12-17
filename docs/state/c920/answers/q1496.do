* Reprint the figures of question q1496 of chain 920 from q1496.csv (Stata; not run here).
* In how many months from June 2018 to May 2025 did solar supply more of California's grid than natural gas?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1496.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
