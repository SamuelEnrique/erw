* Reprint the figures of question q149 of chain 920 from q149.csv (Stata; not run here).
* Does the country use more electricity than ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q149.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = u2016; expected 2877741753.13
quietly summarize value if role == "u2016"
scalar f1 = r(sum)
display "u2016 = " %20.6f f1
* f2 = u2025; expected 3114844003.21
quietly summarize value if role == "u2025"
scalar f2 = r(sum)
display "u2025 = " %20.6f f2
* f3 = u2026; expected 3189191158.9700003
quietly summarize value if role == "u2026"
scalar f3 = r(sum)
display "u2026 = " %20.6f f3
* f4 = pct16; expected 10.822701707032945
scalar f4 = (f3/f1-1)*100
display "pct16 = " %20.6f f4
* f5 = pct25; expected 2.386866105762664
scalar f5 = (f3/f2-1)*100
display "pct25 = " %20.6f f5
* f6 = res2016; expected 1095025240.41
quietly summarize value if role == "res2016"
scalar f6 = r(sum)
display "res2016 = " %20.6f f6
* f7 = res2026; expected 1204880777.0
quietly summarize value if role == "res2026"
scalar f7 = r(sum)
display "res2026 = " %20.6f f7
* f8 = res_pct; expected 10.032237845847991
scalar f8 = (f7/f6-1)*100
display "res_pct = " %20.6f f8
* f9 = com2016; expected 1038996621.01
quietly summarize value if role == "com2016"
scalar f9 = r(sum)
display "com2016 = " %20.6f f9
* f10 = com2026; expected 1184249966.17
quietly summarize value if role == "com2026"
scalar f10 = r(sum)
display "com2026 = " %20.6f f10
* f11 = com_pct; expected 13.98015568316291
scalar f11 = (f10/f9-1)*100
display "com_pct = " %20.6f f11
* f12 = ind2016; expected 738080144.41
quietly summarize value if role == "ind2016"
scalar f12 = r(sum)
display "ind2016 = " %20.6f f12
* f13 = ind2026; expected 794629421.12
quietly summarize value if role == "ind2026"
scalar f13 = r(sum)
display "ind2026 = " %20.6f f13
* f14 = ind_pct; expected 7.661671586519092
scalar f14 = (f13/f12-1)*100
display "ind_pct = " %20.6f f14
