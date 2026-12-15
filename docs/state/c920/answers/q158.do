* Reprint the figures of question q158 of chain 920 from q158.csv (Stata; not run here).
* How much natural gas does the US send to Mexico by pipeline, against what it ships by sea?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q158.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mx26; expected 1904581.0
quietly summarize value if role == "mx2026"
scalar f1 = r(sum)
display "mx26 = " %20.6f f1
* f2 = mx25; expected 1846149.0
quietly summarize value if role == "mx2025"
scalar f2 = r(sum)
display "mx25 = " %20.6f f2
* f3 = mx16; expected 1015128.0
quietly summarize value if role == "mx2016"
scalar f3 = r(sum)
display "mx16 = " %20.6f f3
* f4 = mx_pct; expected 3.16507497498848
scalar f4 = (f1/f2-1)*100
display "mx_pct = " %20.6f f4
* f5 = lng26; expected 4733467.0
quietly summarize value if role == "lng2026"
scalar f5 = r(sum)
display "lng26 = " %20.6f f5
* f6 = lng25; expected 3911153.0
quietly summarize value if role == "lng2025"
scalar f6 = r(sum)
display "lng25 = " %20.6f f6
* f7 = lng16; expected 109039.0
quietly summarize value if role == "lng2016"
scalar f7 = r(sum)
display "lng16 = " %20.6f f7
* f8 = lng_pct; expected 21.024848682728603
scalar f8 = (f5/f6-1)*100
display "lng_pct = " %20.6f f8
* f9 = cn26; expected 825008.0
quietly summarize value if role == "cn2026"
scalar f9 = r(sum)
display "cn26 = " %20.6f f9
* f10 = cn25; expected 737188.0
quietly summarize value if role == "cn2025"
scalar f10 = r(sum)
display "cn25 = " %20.6f f10
* f11 = cn16; expected 555899.0
quietly summarize value if role == "cn2016"
scalar f11 = r(sum)
display "cn16 = " %20.6f f11
* f12 = cn_pct; expected 11.912836345681166
scalar f12 = (f9/f10-1)*100
display "cn_pct = " %20.6f f12
* f13 = lng_over_mx; expected 2.4853062169579556
scalar f13 = f5/f1
display "lng_over_mx = " %20.6f f13
* f14 = mx_grow16; expected 1.8761978784941407
scalar f14 = f1/f3
display "mx_grow16 = " %20.6f f14
* f15 = lng_grow16; expected 43.410770458276396
scalar f15 = f5/f7
display "lng_grow16 = " %20.6f f15
