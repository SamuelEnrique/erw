* Reprint the figures of question q1222 of chain 920 from q1222.csv (Stata; not run here).
* In which hour from 1 to 13 December 2026 did wind make its largest share of the lower 48's electricity, and how large was that share?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q1222.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
