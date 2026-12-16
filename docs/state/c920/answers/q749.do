* Reprint the figures of question q749 of chain 920 from q749.csv (Stata; not run here).
* How many hours below freezing did each grid region have from Christmas to New Year's Day, in 2021, 2022 and 2023?
* The csv's first 18 lines are its provenance comment; its header is line 19.
import delimited using "q749.csv", clear varnames(19) rowrange(20) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
