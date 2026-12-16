* Reprint the figures of question q799 of chain 920 from q799.csv (Stata; not run here).
* In the ERW's forecast tool, for which grid does the temperature move demand the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q799.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
