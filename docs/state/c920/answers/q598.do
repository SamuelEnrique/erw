* Reprint the figures of question q598 of chain 920 from q598.csv (Stata; not run here).
* Which European Union country gets the most of its energy from renewables, and which rose the most in ten years?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q598.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = members_2024; expected 27.0
quietly summarize value if role == "m24"
scalar f1 = r(N)
display "members_2024 = " %20.6f f1
* f2 = top_pct; expected 62.846
quietly summarize value if role == "m24"
scalar f2 = r(max)
display "top_pct = " %20.6f f2
* f3 = top_geo; expected SE
quietly summarize value if role == "m24"
levelsof label if role == "m24" & value == r(max), local(f3) clean
display "top_geo = `f3'"
* f4 = low_pct; expected 14.336
quietly summarize value if role == "m24"
scalar f4 = r(min)
display "low_pct = " %20.6f f4
* f5 = low_geo; expected BE
quietly summarize value if role == "m24"
levelsof label if role == "m24" & value == r(min), local(f5) clean
display "low_geo = `f5'"
* f6 = eu27_pct_2024; expected 25.241
quietly summarize value if role == "eu24"
assert r(N) == 1
scalar f6 = r(mean)
display "eu27_pct_2024 = " %20.6f f6
* f7 = eu27_pct_2014; expected 17.416
quietly summarize value if role == "eu14"
assert r(N) == 1
scalar f7 = r(mean)
display "eu27_pct_2014 = " %20.6f f7
