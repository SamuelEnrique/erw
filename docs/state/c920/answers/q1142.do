* Reprint the figures of question q1142 of chain 920 from q1142.csv (Stata; not run here).
* In which week of the year are Norway's hydropower lakes usually fullest (1995 to 2025), and was 2026's highest filling to mid-October lower than every year's held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1142.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
