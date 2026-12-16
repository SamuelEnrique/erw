* Reprint the figures of question q429 of chain 920 from q429.csv (Stata; not run here).
* How much of America's coal comes from its single largest mine?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q429.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tons_total_2024; expected 512540324.0
quietly summarize value if role == "all2024"
scalar f1 = r(sum)
display "tons_total_2024 = " %20.6f f1
* f2 = tons_top_2024; expected 59793304.0
quietly summarize value if role == "top2024"
scalar f2 = r(sum)
display "tons_top_2024 = " %20.6f f2
* f3 = share_top_2024; expected 11.666068248710125
scalar f3 = f2/f1*100
display "share_top_2024 = " %20.6f f3
* f4 = tons_second_2024; expected 44480976.0
quietly summarize value if role == "sec2024"
scalar f4 = r(sum)
display "tons_second_2024 = " %20.6f f4
* f5 = ten_2024; expected 200568449.0
quietly summarize value if role == "ten2024"
scalar f5 = r(sum)
display "ten_2024 = " %20.6f f5
* f6 = share_top10_2024; expected 39.13222816006181
scalar f6 = f5/f1*100
display "share_top10_2024 = " %20.6f f6
* f7 = tons_total_2014; expected 1000048758.0
quietly summarize value if role == "all2014"
scalar f7 = r(sum)
display "tons_total_2014 = " %20.6f f7
* f8 = tons_top_2014; expected 117965515.0
quietly summarize value if role == "top2014"
scalar f8 = r(sum)
display "tons_top_2014 = " %20.6f f8
* f9 = share_top_2014; expected 11.79597635178504
scalar f9 = f8/f7*100
display "share_top_2014 = " %20.6f f9
* f10 = tons_second_2014; expected 101016860.0
quietly summarize value if role == "sec2014"
scalar f10 = r(sum)
display "tons_second_2014 = " %20.6f f10
* f11 = ten_2014; expected 386504188.0
quietly summarize value if role == "ten2014"
scalar f11 = r(sum)
display "ten_2014 = " %20.6f f11
* f12 = share_top10_2014; expected 38.648534374760956
scalar f12 = f11/f7*100
display "share_top10_2014 = " %20.6f f12
