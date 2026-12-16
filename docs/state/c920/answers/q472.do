* Reprint the figures of question q472 of chain 920 from q472.csv (Stata; not run here).
* How much do the firms that host data and computers take in a quarter now, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q472.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rev_2211_2014; expected 111013000000.0
quietly summarize value if role == "rev_2211_2014"
assert r(N) == 1
scalar f1 = r(mean)
display "rev_2211_2014 = " %20.6f f1
* f2 = rev_2211_2019; expected 111060000000.0
quietly summarize value if role == "rev_2211_2019"
assert r(N) == 1
scalar f2 = r(mean)
display "rev_2211_2019 = " %20.6f f2
* f3 = rev_2211_2024; expected 136368000000.0
quietly summarize value if role == "rev_2211_2024"
assert r(N) == 1
scalar f3 = r(mean)
display "rev_2211_2024 = " %20.6f f3
* f4 = rev_518_2014; expected 32080000000.0
quietly summarize value if role == "rev_518_2014"
assert r(N) == 1
scalar f4 = r(mean)
display "rev_518_2014 = " %20.6f f4
* f5 = rev_518_2019; expected 54339000000.0
quietly summarize value if role == "rev_518_2019"
assert r(N) == 1
scalar f5 = r(mean)
display "rev_518_2019 = " %20.6f f5
* f6 = rev_518_2024; expected 99816000000.0
quietly summarize value if role == "rev_518_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "rev_518_2024 = " %20.6f f6
* f7 = hosting_change_5y; expected 83.69127146248552
scalar f7 = (f6/f5-1)*100
display "hosting_change_5y = " %20.6f f7
* f8 = hosting_on_2014; expected 3.1114713216957606
scalar f8 = f6/f4
display "hosting_on_2014 = " %20.6f f8
* f9 = hosting_of_electric; expected 73.19605772615276
scalar f9 = f6/f3*100
display "hosting_of_electric = " %20.6f f9
