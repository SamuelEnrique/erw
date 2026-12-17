* Reprint the figures of question q1141 of chain 920 from q1141.csv (Stata; not run here).
* In the newest week held (to 19 October 2026), in which states did homes pay the most and the least for heating oil and for propane, and how wide is each gap?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1141.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
