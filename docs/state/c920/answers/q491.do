* Reprint the figures of question q491 of chain 920 from q491.csv (Stata; not run here).
* How much of its energy does Europe buy from abroad, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q491.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = eu_max; expected 62.513
quietly summarize value if role == "all"
scalar f1 = r(max)
display "eu_max = " %20.6f f1
* f2 = eu_max_year; expected 2022
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f2) clean
display "eu_max_year = `f2'"
* f3 = eu_2024; expected 57.286
quietly summarize value if role == "eu_2024"
assert r(N) == 1
scalar f3 = r(mean)
display "eu_2024 = " %20.6f f3
* f4 = eu_2022; expected 62.513
quietly summarize value if role == "eu_2022"
assert r(N) == 1
scalar f4 = r(mean)
display "eu_2022 = " %20.6f f4
* f5 = eu_2014; expected 54.4
quietly summarize value if role == "eu_2014"
assert r(N) == 1
scalar f5 = r(mean)
display "eu_2014 = " %20.6f f5
