* Reprint the figures of question q1155 of chain 920 from q1155.csv (Stata; not run here).
* How many of America's grids used more electricity in 2025 than in 2019, and which grew the most over the six years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1155.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
