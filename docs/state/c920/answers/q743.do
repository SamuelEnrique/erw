* Reprint the figures of question q743 of chain 920 from q743.csv (Stata; not run here).
* In Winter Storm Elliott (23 to 25 December 2022), which grid's net imports swung furthest from its ordinary December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q743.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
