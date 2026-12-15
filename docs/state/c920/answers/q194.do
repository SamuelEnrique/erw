* Reprint the figures of question q194 of chain 920 from q194.csv (Stata; not run here).
* How much of the crude oil America's refineries run comes from abroad, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q194.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = imp16; expected 7899.207547169812
quietly summarize value if role == "imp16"
scalar f1 = r(mean)
display "imp16 = " %20.6f f1
* f2 = run16; expected 16242.66037735849
quietly summarize value if role == "run16"
scalar f2 = r(mean)
display "run16 = " %20.6f f2
* f3 = net16; expected 7414.132075471698
quietly summarize value if role == "net16"
scalar f3 = r(mean)
display "net16 = " %20.6f f3
* f4 = imp_share16; expected 48.63247376754203
scalar f4 = f1/f2*100
display "imp_share16 = " %20.6f f4
* f5 = net_share16; expected 45.64604506418574
scalar f5 = f3/f2*100
display "net_share16 = " %20.6f f5
* f6 = n16; expected 53.0
quietly summarize value if role == "run16"
scalar f6 = r(N)
display "n16 = " %20.6f f6
* f7 = imp26; expected 6163.104166666667
quietly summarize value if role == "imp26"
scalar f7 = r(mean)
display "imp26 = " %20.6f f7
* f8 = run26; expected 16706.979166666668
quietly summarize value if role == "run26"
scalar f8 = r(mean)
display "run26 = " %20.6f f8
* f9 = net26; expected 1964.2083333333333
quietly summarize value if role == "net26"
scalar f9 = r(mean)
display "net26 = " %20.6f f9
* f10 = imp_share26; expected 36.88939876673296
scalar f10 = f7/f8*100
display "imp_share26 = " %20.6f f10
* f11 = net_share26; expected 11.75681320805302
scalar f11 = f9/f8*100
display "net_share26 = " %20.6f f11
* f12 = n26; expected 48.0
quietly summarize value if role == "run26"
scalar f12 = r(N)
display "n26 = " %20.6f f12
