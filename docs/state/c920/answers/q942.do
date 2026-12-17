* Reprint the figures of question q942 of chain 920 from q942.csv (Stata; not run here).
* Was the autumn of 2026 so far colder or warmer than the autumn of 2025 where the grids measure their weather, counted in heating degree days?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q942.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
