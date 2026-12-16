* Reprint the figures of question q515 of chain 920 from q515.csv (Stata; not run here).
* What did America's coal sell for abroad this year, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q515.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = price_2025; expected 107.59
quietly summarize value if role == "p2025"
assert r(N) == 1
scalar f1 = r(mean)
display "price_2025 = " %20.6f f1
* f2 = price_2015; expected 76.89
quietly summarize value if role == "p2015"
assert r(N) == 1
scalar f2 = r(mean)
display "price_2015 = " %20.6f f2
* f3 = price_max; expected 206.74
quietly summarize value if role == "price"
scalar f3 = r(max)
display "price_max = " %20.6f f3
* f4 = price_max_label; expected 2022
quietly summarize value if role == "price"
levelsof label if role == "price" & value == r(max), local(f4) clean
display "price_max_label = `f4'"
* f5 = years_held; expected 26.0
quietly summarize value if role == "price"
scalar f5 = r(N)
display "years_held = " %20.6f f5
* f6 = change_25_15; expected 39.9271686825335
scalar f6 = (f1/f2-1)*100
display "change_25_15 = " %20.6f f6
