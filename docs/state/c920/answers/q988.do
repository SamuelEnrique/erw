* Reprint the figures of question q988 of chain 920 from q988.csv (Stata; not run here).
* How much did the federal government collect from oil and gas on public land and offshore from January to August 2026, against the same months of 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q988.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
