* Reprint the figures of question q599 of chain 920 from q599.csv (Stata; not run here).
* In which European country does electricity make up the largest share of the energy people and firms use?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q599.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = countries_2023; expected 35.0
quietly summarize value if role == "c"
scalar f1 = r(N)
display "countries_2023 = " %20.6f f1
* f2 = low_pct; expected 14.327
quietly summarize value if role == "c"
scalar f2 = r(min)
display "low_pct = " %20.6f f2
* f3 = low_geo; expected LV
quietly summarize value if role == "c"
levelsof label if role == "c" & value == r(min), local(f3) clean
display "low_geo = `f3'"
* f4 = eu27_pct; expected 22.917
quietly summarize value if role == "eu"
assert r(N) == 1
scalar f4 = r(mean)
display "eu27_pct = " %20.6f f4
