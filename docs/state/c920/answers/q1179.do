* Reprint the figures of question q1179 of chain 920 from q1179.csv (Stata; not run here).
* How much more electricity did Fiji make in 2024 than in 2011, and how much of it came from diesel and oil?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1179.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
