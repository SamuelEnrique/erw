* Reprint the figures of question q433 of chain 920 from q433.csv (Stata; not run here).
* How much of Europe's imported gas came from Russia in the newest year held, against 2021?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q433.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = areas_2015; expected 28.0
quietly summarize value if role == "a2015"
scalar f1 = r(N)
display "areas_2015 = " %20.6f f1
* f2 = areas_ge50_2015; expected 17.0
quietly summarize value if role == "ge2015"
scalar f2 = r(N)
display "areas_ge50_2015 = " %20.6f f2
* f3 = areas_2020; expected 32.0
quietly summarize value if role == "a2020"
scalar f3 = r(N)
display "areas_2020 = " %20.6f f3
* f4 = areas_ge50_2020; expected 17.0
quietly summarize value if role == "ge2020"
scalar f4 = r(N)
display "areas_ge50_2020 = " %20.6f f4
* f5 = ru_DE_2020; expected 68.66
quietly summarize value if role == "ruDE"
assert r(N) == 1
scalar f5 = r(mean)
display "ru_DE_2020 = " %20.6f f5
* f6 = ru_IT_2020; expected 43.72
quietly summarize value if role == "ruIT"
assert r(N) == 1
scalar f6 = r(mean)
display "ru_IT_2020 = " %20.6f f6
* f7 = ru_FR_2020; expected 19.04
quietly summarize value if role == "ruFR"
assert r(N) == 1
scalar f7 = r(mean)
display "ru_FR_2020 = " %20.6f f7
* f8 = ru_PL_2020; expected 69.56
quietly summarize value if role == "ruPL"
assert r(N) == 1
scalar f8 = r(mean)
display "ru_PL_2020 = " %20.6f f8
* f9 = ru_NL_2020; expected 33.18
quietly summarize value if role == "ruNL"
assert r(N) == 1
scalar f9 = r(mean)
display "ru_NL_2020 = " %20.6f f9
