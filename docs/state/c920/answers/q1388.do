* Reprint the figures of question q1388 of chain 920 from q1388.csv (Stata; not run here).
* In how many of the months from January to August 2026 did America use more energy, from every source, than in the same month of 2025, and in how many did it use more renewable energy?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1388.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
