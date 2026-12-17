* Reprint the figures of question q787 of chain 920 from q787.csv (Stata; not run here).
* In Belgium, how much less electricity is used in the week between Christmas and New Year than in the first week of December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q787.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
