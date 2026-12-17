* Reprint the figures of question q513 of chain 920 from q513.csv (Stata; not run here).
* How old is the typical hydropower generator running in the US?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q513.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = cap_pre; expected 29428.3277
quietly summarize value if role == "cap_pre1960"
scalar f1 = r(sum)
display "cap_pre = " %20.6f f1
* f2 = cap_post_; expected 73217.68025
quietly summarize value if role == "cap_post"
scalar f2 = r(sum)
display "cap_post_ = " %20.6f f2
* f3 = units_before_1960; expected 2378.0
quietly summarize value if role == "cap_pre1960"
scalar f3 = r(N)
display "units_before_1960 = " %20.6f f3
* f4 = units_after; expected 2841.0
quietly summarize value if role == "cap_post"
scalar f4 = r(N)
display "units_after = " %20.6f f4
* f5 = units_refurbished; expected 164.0
quietly summarize value if role == "refurbished"
scalar f5 = r(N)
display "units_refurbished = " %20.6f f5
