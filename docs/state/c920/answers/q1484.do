* Reprint the figures of question q1484 of chain 920 from q1484.csv (Stata; not run here).
* What did CAISO's day-ahead spinning reserve cost on average from 1 to 16 December 2026, against the same days of 2023, 2024 and 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1484.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
