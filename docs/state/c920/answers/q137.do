* Reprint the figures of question q137 of chain 920 from q137.csv (Stata; not run here).
* Does the United States now sell more oil and fuel abroad than it buys?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q137.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = t2010; expected 9439.916666666666
quietly summarize value if role == "t2010"
scalar f1 = r(mean)
display "t2010 = " %20.6f f1
* f2 = t2011; expected 8447.083333333334
quietly summarize value if role == "t2011"
scalar f2 = r(mean)
display "t2011 = " %20.6f f2
* f3 = t2012; expected 7393.916666666667
quietly summarize value if role == "t2012"
scalar f3 = r(mean)
display "t2012 = " %20.6f f3
* f4 = t2013; expected 6236.0
quietly summarize value if role == "t2013"
scalar f4 = r(mean)
display "t2013 = " %20.6f f4
* f5 = t2014; expected 5068.25
quietly summarize value if role == "t2014"
scalar f5 = r(mean)
display "t2014 = " %20.6f f5
* f6 = t2015; expected 4708.0
quietly summarize value if role == "t2015"
scalar f6 = r(mean)
display "t2015 = " %20.6f f6
* f7 = t2016; expected 4795.833333333333
quietly summarize value if role == "t2016"
scalar f7 = r(mean)
display "t2016 = " %20.6f f7
* f8 = t2017; expected 3765.0
quietly summarize value if role == "t2017"
scalar f8 = r(mean)
display "t2017 = " %20.6f f8
* f9 = t2018; expected 2343.0
quietly summarize value if role == "t2018"
scalar f9 = r(mean)
display "t2018 = " %20.6f f9
* f10 = t2019; expected 664.3333333333334
quietly summarize value if role == "t2019"
scalar f10 = r(mean)
display "t2019 = " %20.6f f10
* f11 = t2020; expected -634.3333333333334
quietly summarize value if role == "t2020"
scalar f11 = r(mean)
display "t2020 = " %20.6f f11
* f12 = t2021; expected -58.0
quietly summarize value if role == "t2021"
scalar f12 = r(mean)
display "t2021 = " %20.6f f12
* f13 = t2022; expected -1187.1666666666667
quietly summarize value if role == "t2022"
scalar f13 = r(mean)
display "t2022 = " %20.6f f13
* f14 = t2023; expected -1698.5833333333333
quietly summarize value if role == "t2023"
scalar f14 = r(mean)
display "t2023 = " %20.6f f14
* f15 = t2024; expected -2274.25
quietly summarize value if role == "t2024"
scalar f15 = r(mean)
display "t2024 = " %20.6f f15
* f16 = t2025; expected -2850.3333333333335
quietly summarize value if role == "t2025"
scalar f16 = r(mean)
display "t2025 = " %20.6f f16
* f17 = t26; expected -4227.857142857143
quietly summarize value if role == "t26"
scalar f17 = r(mean)
display "t26 = " %20.6f f17
* f18 = c26; expected 1716.7142857142858
quietly summarize value if role == "c26"
scalar f18 = r(mean)
display "c26 = " %20.6f f18
* f19 = p26; expected -5944.857142857143
quietly summarize value if role == "p26"
scalar f19 = r(mean)
display "p26 = " %20.6f f19
* f20 = months26; expected 7.0
quietly summarize value if role == "t26"
scalar f20 = r(N)
display "months26 = " %20.6f f20
