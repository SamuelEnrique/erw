* Reprint the figures of question q1163 of chain 920 from q1163.csv (Stata; not run here).
* In which month of the year does California throw away the most solar power, and how much did it throw away in the months of 2026 held (to October), against the same months of 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1163.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
