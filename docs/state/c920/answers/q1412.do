* Reprint the figures of question q1412 of chain 920 from q1412.csv (Stata; not run here).
* Of the World Bank's nine energy prices (four crude oils, two coals, three gases), how many were lower in September 2026 than in September 2025, and how many lower than in September 2022?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1412.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
