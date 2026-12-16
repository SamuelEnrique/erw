* Reprint the figures of question q772 of chain 920 from q772.csv (Stata; not run here).
* In which months does the ERW's model of California's Flex Alerts put the risk highest, and is December ever among them?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q772.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
