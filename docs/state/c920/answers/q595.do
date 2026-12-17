* Reprint the figures of question q595 of chain 920 from q595.csv (Stata; not run here).
* Which European Union country added the most solar capacity in the newest year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q595.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = eu27_mw_2024; expected 306133.28
quietly summarize value if role == "eu24"
assert r(N) == 1
scalar f1 = r(mean)
display "eu27_mw_2024 = " %20.6f f1
* f2 = eu27_mw_2023; expected 247004.343
quietly summarize value if role == "eu23"
assert r(N) == 1
scalar f2 = r(mean)
display "eu27_mw_2023 = " %20.6f f2
* f3 = eu27_added_mw; expected 59128.937000000034
scalar f3 = f1-f2
display "eu27_added_mw = " %20.6f f3
