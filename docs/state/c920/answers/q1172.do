* Reprint the figures of question q1172 of chain 920 from q1172.csv (Stata; not run here).
* How many of America's coal mines produced coal in 2024, against 2001, and how much of all the coal did the ten largest produce?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1172.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
