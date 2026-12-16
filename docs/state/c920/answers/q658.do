* Reprint the figures of question q658 of chain 920 from q658.csv (Stata; not run here).
* How much of the electricity Luxembourg's suppliers sell comes from renewable sources, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q658.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = renewable_pct_2009; expected 21.3
quietly summarize value if role == "l03_2009"
assert r(N) == 1
scalar f1 = r(mean)
display "renewable_pct_2009 = " %20.6f f1
* f2 = renewable_pct_2014; expected 60.4
quietly summarize value if role == "l03_2014"
assert r(N) == 1
scalar f2 = r(mean)
display "renewable_pct_2014 = " %20.6f f2
* f3 = renewable_pct_2024; expected 66.5
quietly summarize value if role == "l03_2024"
assert r(N) == 1
scalar f3 = r(mean)
display "renewable_pct_2024 = " %20.6f f3
* f4 = highest_year; expected 2023
quietly summarize value if role == "r"
levelsof label if role == "r" & value == r(max), local(f4) clean
display "highest_year = `f4'"
* f5 = highest_pct; expected 68.1
quietly summarize value if role == "r"
scalar f5 = r(max)
display "highest_pct = " %20.6f f5
* f6 = hydro_pct_2024; expected 48.8
quietly summarize value if role == "sl07_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "hydro_pct_2024 = " %20.6f f6
* f7 = fossil_pct_2024; expected 20.9
quietly summarize value if role == "l01_2024"
assert r(N) == 1
scalar f7 = r(mean)
display "fossil_pct_2024 = " %20.6f f7
