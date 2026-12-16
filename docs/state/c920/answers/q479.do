* Reprint the figures of question q479 of chain 920 from q479.csv (Stata; not run here).
* Do new wind farms run harder than old ones?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q479.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = plants_new; expected 246.0
quietly summarize value if role == "new"
scalar f1 = r(N)
display "plants_new = " %20.6f f1
* f2 = plants_mid; expected 299.0
quietly summarize value if role == "mid"
scalar f2 = r(N)
display "plants_mid = " %20.6f f2
* f3 = plants_old; expected 69.0
quietly summarize value if role == "old"
scalar f3 = r(N)
display "plants_old = " %20.6f f3
