* Reprint the figures of question q1152 of chain 920 from q1152.csv (Stata; not run here).
* In which months of the year did America's offshore oil and gas platforms report the most incidents, 2018 to 2024, and how quiet is December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1152.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
