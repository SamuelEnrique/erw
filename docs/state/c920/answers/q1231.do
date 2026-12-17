* Reprint the figures of question q1231 of chain 920 from q1231.csv (Stata; not run here).
* Which state had the most very large new loads, such as data centres, made public from May 2024 to September 2026, and how many megawatts did they ask for?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1231.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
