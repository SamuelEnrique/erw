* Reprint the figures of question q1368 of chain 920 from q1368.csv (Stata; not run here).
* At how many of the grid operators EIA reports was the busiest day of the winter of 2025 to 2026 (December to February) busier than the busiest day of the summer of 2025 (June to August)?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1368.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
