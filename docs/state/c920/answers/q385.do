* Reprint the figures of question q385 of chain 920 from q385.csv (Stata; not run here).
* How many days could the country's coal power plants keep running on the coal in their yards going into this winter, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q385.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tons_newest; expected 108804763.0
quietly summarize value if role == "newest"
assert r(N) == 1
scalar f1 = r(mean)
display "tons_newest = " %20.6f f1
* f2 = tons_five_years_before; expected 94974288.0
quietly summarize value if role == "five"
assert r(N) == 1
scalar f2 = r(mean)
display "tons_five_years_before = " %20.6f f2
* f3 = newest_vs_five; expected 14.562336071421766
scalar f3 = (f1/f2-1)*100
display "newest_vs_five = " %20.6f f3
* f4 = tons_oct_2025; expected 109329195.0
quietly summarize value if role == "o25"
assert r(N) == 1
scalar f4 = r(mean)
display "tons_oct_2025 = " %20.6f f4
* f5 = tons_oct_2020; expected 132057870.0
quietly summarize value if role == "o20"
assert r(N) == 1
scalar f5 = r(mean)
display "tons_oct_2020 = " %20.6f f5
* f6 = oct_max; expected 199476596.0
quietly summarize value if role == "octs"
scalar f6 = r(max)
display "oct_max = " %20.6f f6
* f7 = oct_max_at; expected 2009-10
quietly summarize value if role == "octs"
levelsof label if role == "octs" & value == r(max), local(f7) clean
display "oct_max_at = `f7'"
* f8 = oct_min; expected 81879539.0
quietly summarize value if role == "octs"
scalar f8 = r(min)
display "oct_min = " %20.6f f8
* f9 = oct_min_at; expected 2021-10
quietly summarize value if role == "octs"
levelsof label if role == "octs" & value == r(min), local(f9) clean
display "oct_min_at = `f9'"
