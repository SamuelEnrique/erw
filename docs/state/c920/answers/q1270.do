* Reprint the figures of question q1270 of chain 920 from q1270.csv (Stata; not run here).
* How many public stations sold fuels other than electricity to drivers in 2025, against 2015, and which fuel's stations grew the most?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1270.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
