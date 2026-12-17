* Reprint the figures of question q701 of chain 920 from q701.csv (Stata; not run here).
* In the winter storm of Christmas 2022, how much power did the grids hit hardest bring in from their neighbours on the worst day, against the week before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q701.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
