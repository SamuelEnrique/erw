* Reprint the figures of question q144 of chain 920 from q144.csv (Stata; not run here).
* Are the refineries running harder in December than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q144.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = d2011; expected 85.38
quietly summarize value if role == "d2011"
scalar f1 = r(mean)
display "d2011 = " %20.6f f1
* f2 = s2011; expected 88.73076923076923
quietly summarize value if role == "s2011"
scalar f2 = r(mean)
display "s2011 = " %20.6f f2
* f3 = d2012; expected 90.65
quietly summarize value if role == "d2012"
scalar f3 = r(mean)
display "d2012 = " %20.6f f3
* f4 = s2012; expected 91.64999999999999
quietly summarize value if role == "s2012"
scalar f4 = r(mean)
display "s2012 = " %20.6f f4
* f5 = d2013; expected 92.3
quietly summarize value if role == "d2013"
scalar f5 = r(mean)
display "d2013 = " %20.6f f5
* f6 = s2013; expected 90.93846153846154
quietly summarize value if role == "s2013"
scalar f6 = r(mean)
display "s2013 = " %20.6f f6
* f7 = d2014; expected 94.2
quietly summarize value if role == "d2014"
scalar f7 = r(mean)
display "d2014 = " %20.6f f7
* f8 = s2014; expected 91.67692307692307
quietly summarize value if role == "s2014"
scalar f8 = r(mean)
display "s2014 = " %20.6f f8
* f9 = d2015; expected 92.225
quietly summarize value if role == "d2015"
scalar f9 = r(mean)
display "d2015 = " %20.6f f9
* f10 = s2015; expected 94.76153846153845
quietly summarize value if role == "s2015"
scalar f10 = r(mean)
display "s2015 = " %20.6f f10
* f11 = d2016; expected 91.08
quietly summarize value if role == "d2016"
scalar f11 = r(mean)
display "d2016 = " %20.6f f11
* f12 = s2016; expected 92.3153846153846
quietly summarize value if role == "s2016"
scalar f12 = r(mean)
display "s2016 = " %20.6f f12
* f13 = d2017; expected 94.74
quietly summarize value if role == "d2017"
scalar f13 = r(mean)
display "d2017 = " %20.6f f13
* f14 = s2017; expected 94.70769230769231
quietly summarize value if role == "s2017"
scalar f14 = r(mean)
display "s2017 = " %20.6f f14
* f15 = d2018; expected 95.7
quietly summarize value if role == "d2018"
scalar f15 = r(mean)
display "d2018 = " %20.6f f15
* f16 = s2018; expected 96.35714285714286
quietly summarize value if role == "s2018"
scalar f16 = r(mean)
display "s2018 = " %20.6f f16
* f17 = d2019; expected 92.25
quietly summarize value if role == "d2019"
scalar f17 = r(mean)
display "d2019 = " %20.6f f17
* f18 = s2019; expected 94.44615384615385
quietly summarize value if role == "s2019"
scalar f18 = r(mean)
display "s2019 = " %20.6f f18
* f19 = d2020; expected 79.1
quietly summarize value if role == "d2020"
scalar f19 = r(mean)
display "d2020 = " %20.6f f19
* f20 = s2020; expected 77.70769230769231
quietly summarize value if role == "s2020"
scalar f20 = r(mean)
display "s2020 = " %20.6f f20
* f21 = d2021; expected 89.74
quietly summarize value if role == "d2021"
scalar f21 = r(mean)
display "d2021 = " %20.6f f21
* f22 = s2021; expected 91.88461538461539
quietly summarize value if role == "s2021"
scalar f22 = r(mean)
display "s2021 = " %20.6f f22
* f23 = d2022; expected 90.03999999999999
quietly summarize value if role == "d2022"
scalar f23 = r(mean)
display "d2022 = " %20.6f f23
* f24 = s2022; expected 93.65384615384616
quietly summarize value if role == "s2022"
scalar f24 = r(mean)
display "s2022 = " %20.6f f24
* f25 = d2023; expected 91.97999999999999
quietly summarize value if role == "d2023"
scalar f25 = r(mean)
display "d2023 = " %20.6f f25
* f26 = s2023; expected 93.56153846153846
quietly summarize value if role == "s2023"
scalar f26 = r(mean)
display "s2023 = " %20.6f f26
* f27 = d2024; expected 92.35
quietly summarize value if role == "d2024"
scalar f27 = r(mean)
display "d2024 = " %20.6f f27
* f28 = s2024; expected 92.76153846153846
quietly summarize value if role == "s2024"
scalar f28 = r(mean)
display "s2024 = " %20.6f f28
* f29 = d2025; expected 94.65
quietly summarize value if role == "d2025"
scalar f29 = r(mean)
display "d2025 = " %20.6f f29
* f30 = s2025; expected 95.03076923076924
quietly summarize value if role == "s2025"
scalar f30 = r(mean)
display "s2025 = " %20.6f f30
* f31 = dall; expected 91.03787878787878
quietly summarize value if role == "dall"
scalar f31 = r(mean)
display "dall = " %20.6f f31
* f32 = sall; expected 92.03248730964468
quietly summarize value if role == "sall"
scalar f32 = r(mean)
display "sall = " %20.6f f32
* f33 = gap; expected -0.9946085217658975
scalar f33 = f31-f32
display "gap = " %20.6f f33
* f34 = s2026; expected 96.56153846153846
quietly summarize value if role == "s2026"
scalar f34 = r(mean)
display "s2026 = " %20.6f f34
* f35 = now; expected 97.8
quietly summarize value if role == "now"
assert r(N) == 1
scalar f35 = r(mean)
display "now = " %20.6f f35
