* Reprint the figures of question q1125 of chain 920 from q1125.csv (Stata; not run here).
* How much energy did Texas's batteries agree a day ahead to buy for charging from 6 December 2025 to 2 September 2026, against what they agreed to sell?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1125.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
