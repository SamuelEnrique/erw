* Reprint the figures of question q145 of chain 920 from q145.csv (Stata; not run here).
* Did the country make more ethanol for gasoline this year than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q145.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = e2011; expected 900.7142857142857
quietly summarize value if role == "e2011"
scalar f1 = r(mean)
display "e2011 = " %20.6f f1
* f2 = e2012; expected 887.4285714285714
quietly summarize value if role == "e2012"
scalar f2 = r(mean)
display "e2012 = " %20.6f f2
* f3 = e2013; expected 845.2857142857143
quietly summarize value if role == "e2013"
scalar f3 = r(mean)
display "e2013 = " %20.6f f3
* f4 = e2014; expected 925.2857142857143
quietly summarize value if role == "e2014"
scalar f4 = r(mean)
display "e2014 = " %20.6f f4
* f5 = e2015; expected 960.1428571428571
quietly summarize value if role == "e2015"
scalar f5 = r(mean)
display "e2015 = " %20.6f f5
* f6 = e2016; expected 989.0
quietly summarize value if role == "e2016"
scalar f6 = r(mean)
display "e2016 = " %20.6f f6
* f7 = e2017; expected 1029.5714285714287
quietly summarize value if role == "e2017"
scalar f7 = r(mean)
display "e2017 = " %20.6f f7
* f8 = e2018; expected 1052.2857142857142
quietly summarize value if role == "e2018"
scalar f8 = r(mean)
display "e2018 = " %20.6f f8
* f9 = e2019; expected 1032.7142857142858
quietly summarize value if role == "e2019"
scalar f9 = r(mean)
display "e2019 = " %20.6f f9
* f10 = e2020; expected 873.8571428571429
quietly summarize value if role == "e2020"
scalar f10 = r(mean)
display "e2020 = " %20.6f f10
* f11 = e2021; expected 953.5714285714286
quietly summarize value if role == "e2021"
scalar f11 = r(mean)
display "e2021 = " %20.6f f11
* f12 = e2022; expected 1014.2857142857143
quietly summarize value if role == "e2022"
scalar f12 = r(mean)
display "e2022 = " %20.6f f12
* f13 = e2023; expected 1003.2857142857143
quietly summarize value if role == "e2023"
scalar f13 = r(mean)
display "e2023 = " %20.6f f13
* f14 = e2024; expected 1039.857142857143
quietly summarize value if role == "e2024"
scalar f14 = r(mean)
display "e2024 = " %20.6f f14
* f15 = e2025; expected 1064.0
quietly summarize value if role == "e2025"
scalar f15 = r(mean)
display "e2025 = " %20.6f f15
* f16 = e2026; expected 1096.142857142857
quietly summarize value if role == "e2026"
scalar f16 = r(mean)
display "e2026 = " %20.6f f16
* f17 = pct25; expected 3.0209452201933384
scalar f17 = (f16/f15-1)*100
display "pct25 = " %20.6f f17
