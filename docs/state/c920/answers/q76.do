* Reprint the figures of question q76 of chain 920 from q76.csv (Stata; not run here).
* What share of all the new generating capacity switched on in 2026 was in Texas?
* The csv's first 8 lines are its provenance comment; its header is line 9.
import delimited using "q76.csv", clear varnames(9) rowrange(10) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tx_mw; expected 13247.0
quietly summarize value if role == "tx"
scalar f1 = r(sum)
display "tx_mw = " %20.6f f1
* f2 = other_mw; expected 33786.2
quietly summarize value if role == "other"
scalar f2 = r(sum)
display "other_mw = " %20.6f f2
* f3 = pop_tx; expected 31709821.0
quietly summarize value if role == "pop_tx"
scalar f3 = r(sum)
display "pop_tx = " %20.6f f3
* f4 = pop_other; expected 310075036.0
quietly summarize value if role == "pop_other"
scalar f4 = r(sum)
display "pop_other = " %20.6f f4
