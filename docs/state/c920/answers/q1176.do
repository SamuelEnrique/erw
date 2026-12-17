* Reprint the figures of question q1176 of chain 920 from q1176.csv (Stata; not run here).
* In which year from 1996 to 2025 was Britain's electricity cleanest per kilowatt-hour, and how much cleaner than in 2012?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1176.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
