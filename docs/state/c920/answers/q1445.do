* Reprint the figures of question q1445 of chain 920 from q1445.csv (Stata; not run here).
* How much of the UK's solar capacity was connected to the local distribution networks rather than the transmission grid at the end of 2025, and which fuel had the most capacity on the distribution networks, against 2011?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1445.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
