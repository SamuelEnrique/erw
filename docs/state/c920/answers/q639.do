* Reprint the figures of question q639 of chain 920 from q639.csv (Stata; not run here).
* How much of Curaçao's electricity comes from wind?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q639.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = production_mwh_2022; expected 866900.0
quietly summarize value if role == "p2022"
assert r(N) == 1
scalar f1 = r(mean)
display "production_mwh_2022 = " %20.6f f1
* f2 = production_mwh_2024; expected 982800.0
quietly summarize value if role == "p2024"
assert r(N) == 1
scalar f2 = r(mean)
display "production_mwh_2024 = " %20.6f f2
* f3 = pct_2024_on_2022; expected 13.369477448379286
scalar f3 = (f2/f1-1)*100
display "pct_2024_on_2022 = " %20.6f f3
