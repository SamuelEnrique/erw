* Reprint the figures of question q1384 of chain 920 from q1384.csv (Stata; not run here).
* At how many of the grid operators EIA reports did the operator take more electricity from its neighbours than it sent them over the winter of 2025 to 2026 (December to February), against the winter of 2019 to 2020?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1384.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
