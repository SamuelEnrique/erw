* Reprint the figures of question q691 of chain 920 from q691.csv (Stata; not run here).
* How much more power did Texas buy a day ahead in 2026 than in 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q691.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = s10; expected 16065420.6
quietly summarize value if role == "m10"
scalar f1 = r(sum)
display "s10 = " %20.6f f1
* f2 = s11; expected 18524646.2
quietly summarize value if role == "m11"
scalar f2 = r(sum)
display "s11 = " %20.6f f2
