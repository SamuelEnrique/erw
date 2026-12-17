* Reprint the figures of question q634 of chain 920 from q634.csv (Stata; not run here).
* What do Europe's mid-sized factories pay for electricity now, against before the gas crisis?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q634.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = de_ge150000_2021; expected 19.3
quietly summarize value if role == "de2021"
assert r(N) == 1
scalar f1 = r(mean)
display "de_ge150000_2021 = " %20.6f f1
* f2 = de_ge150000_2025; expected 22.1774
quietly summarize value if role == "de2025"
assert r(N) == 1
scalar f2 = r(mean)
display "de_ge150000_2025 = " %20.6f f2
