* Reprint the figures of question q1477 of chain 920 from q1477.csv (Stata; not run here).
* On how many hours from June to November 2026 did batteries supply more of California's grid than natural gas, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1477.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
