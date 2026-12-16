* Reprint the figures of question q669 of chain 920 from q669.csv (Stata; not run here).
* How much more solar power could Texas's grid count on in December 2026 than in December 2024?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q669.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = months_n; expected 2.0
quietly summarize value if role == "m"
scalar f1 = r(N)
display "months_n = " %20.6f f1
