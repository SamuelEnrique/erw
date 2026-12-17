* Reprint the figures of question q677 of chain 920 from q677.csv (Stata; not run here).
* Which American grid's demand for electricity grew the most in the newest year held?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q677.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = top_any; expected eia930:ERCO
quietly summarize value if role == "g"
levelsof label if role == "g" & value == r(max), local(f1) clean
display "top_any = `f1'"
* f2 = top_large_pct; expected 5.57
quietly summarize value if role == "g"
scalar f2 = r(max)
display "top_large_pct = " %20.6f f2
* f3 = us48_pct; expected 2.73
quietly summarize value if role == "us"
assert r(N) == 1
scalar f3 = r(mean)
display "us48_pct = " %20.6f f3
* f4 = areas; expected 7.0
quietly summarize value if role == "g"
scalar f4 = r(N)
display "areas = " %20.6f f4
