* Reprint the figures of question q981 of chain 920 from q981.csv (Stata; not run here).
* By how much did the carbon dioxide in the air at Mauna Loa rise from January to September 2026, against the same months of 2025, and was that the largest rise of any year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q981.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
