* Reprint the figures of question q656 of chain 920 from q656.csv (Stata; not run here).
* How much electricity did France's nuclear plants make in the newest year held, against the low of 2022 and against 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q656.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nuclear_mwh_2019; expected 399011587.0
quietly summarize value if role == "n2019"
assert r(N) == 1
scalar f1 = r(mean)
display "nuclear_mwh_2019 = " %20.6f f1
* f2 = nuclear_mwh_2022; expected 294731038.0
quietly summarize value if role == "n2022"
assert r(N) == 1
scalar f2 = r(mean)
display "nuclear_mwh_2022 = " %20.6f f2
* f3 = nuclear_mwh_2024; expected 380451093.0
quietly summarize value if role == "n2024"
assert r(N) == 1
scalar f3 = r(mean)
display "nuclear_mwh_2024 = " %20.6f f3
* f4 = pct_2024_on_2022; expected 29.084162829162217
scalar f4 = (f3/f2-1)*100
display "pct_2024_on_2022 = " %20.6f f4
* f5 = pct_2024_on_2019; expected -4.651617798758312
scalar f5 = (f3/f1-1)*100
display "pct_2024_on_2019 = " %20.6f f5
* f6 = highest_year; expected 2005
quietly summarize value if role == "n"
levelsof label if role == "n" & value == r(max), local(f6) clean
display "highest_year = `f6'"
* f7 = highest_mwh; expected 451529000.0
quietly summarize value if role == "n"
scalar f7 = r(max)
display "highest_mwh = " %20.6f f7
* f8 = lowest_since_1990_year; expected 2022
quietly summarize value if role == "n"
levelsof label if role == "n" & value == r(min), local(f8) clean
display "lowest_since_1990_year = `f8'"
* f9 = total_2024; expected 570904315.0
quietly summarize value if role == "t2024"
assert r(N) == 1
scalar f9 = r(mean)
display "total_2024 = " %20.6f f9
* f10 = share_pct_2024; expected 66.64008013321812
scalar f10 = f3/f9*100
display "share_pct_2024 = " %20.6f f10
