* Reprint the figures of question q1242 of chain 920 from q1242.csv (Stata; not run here).
* In which hour of the day did California turn away the most solar and wind power from January to October 2026, and how much against the same months of 2021?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1242.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
