* Reprint the figures of question q1211 of chain 920 from q1211.csv (Stata; not run here).
* How many data hosting businesses were there in America in 2023, against 2012, and how many people did each employ on average?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1211.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
