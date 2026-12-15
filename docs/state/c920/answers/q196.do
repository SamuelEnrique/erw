* Reprint the figures of question q196 of chain 920 from q196.csv (Stata; not run here).
* Did the US send more crude oil abroad in 2026 than in any year before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q196.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = y2010; expected 33.132075471698116
quietly summarize value if role == "y2010"
scalar f1 = r(mean)
display "y2010 = " %20.6f f1
* f2 = y2011; expected 34.71153846153846
quietly summarize value if role == "y2011"
scalar f2 = r(mean)
display "y2011 = " %20.6f f2
* f3 = y2012; expected 39.5
quietly summarize value if role == "y2012"
scalar f3 = r(mean)
display "y2012 = " %20.6f f3
* f4 = y2013; expected 50.42307692307692
quietly summarize value if role == "y2013"
scalar f4 = r(mean)
display "y2013 = " %20.6f f4
* f5 = y2014; expected 224.07692307692307
quietly summarize value if role == "y2014"
scalar f5 = r(mean)
display "y2014 = " %20.6f f5
* f6 = y2015; expected 493.65384615384613
quietly summarize value if role == "y2015"
scalar f6 = r(mean)
display "y2015 = " %20.6f f6
* f7 = y2016; expected 485.07547169811323
quietly summarize value if role == "y2016"
scalar f7 = r(mean)
display "y2016 = " %20.6f f7
* f8 = y2017; expected 977.6730769230769
quietly summarize value if role == "y2017"
scalar f8 = r(mean)
display "y2017 = " %20.6f f8
* f9 = y2018; expected 1960.1153846153845
quietly summarize value if role == "y2018"
scalar f9 = r(mean)
display "y2018 = " %20.6f f9
* f10 = y2019; expected 2971.3076923076924
quietly summarize value if role == "y2019"
scalar f10 = r(mean)
display "y2019 = " %20.6f f10
* f11 = y2020; expected 3079.25
quietly summarize value if role == "y2020"
scalar f11 = r(mean)
display "y2020 = " %20.6f f11
* f12 = y2021; expected 2907.264150943396
quietly summarize value if role == "y2021"
scalar f12 = r(mean)
display "y2021 = " %20.6f f12
* f13 = y2022; expected 3532.0384615384614
quietly summarize value if role == "y2022"
scalar f13 = r(mean)
display "y2022 = " %20.6f f13
* f14 = y2023; expected 4207.307692307692
quietly summarize value if role == "y2023"
scalar f14 = r(mean)
display "y2023 = " %20.6f f14
* f15 = y2024; expected 4090.75
quietly summarize value if role == "y2024"
scalar f15 = r(mean)
display "y2024 = " %20.6f f15
* f16 = y2025; expected 3865.3653846153848
quietly summarize value if role == "y2025"
scalar f16 = r(mean)
display "y2025 = " %20.6f f16
* f17 = y2026; expected 4198.895833333333
quietly summarize value if role == "y2026"
scalar f17 = r(mean)
display "y2026 = " %20.6f f17
* f18 = n2010; expected 53.0
quietly summarize value if role == "y2010"
scalar f18 = r(N)
display "n2010 = " %20.6f f18
* f19 = n2011; expected 52.0
quietly summarize value if role == "y2011"
scalar f19 = r(N)
display "n2011 = " %20.6f f19
* f20 = n2012; expected 52.0
quietly summarize value if role == "y2012"
scalar f20 = r(N)
display "n2012 = " %20.6f f20
* f21 = n2013; expected 52.0
quietly summarize value if role == "y2013"
scalar f21 = r(N)
display "n2013 = " %20.6f f21
* f22 = n2014; expected 52.0
quietly summarize value if role == "y2014"
scalar f22 = r(N)
display "n2014 = " %20.6f f22
* f23 = n2015; expected 52.0
quietly summarize value if role == "y2015"
scalar f23 = r(N)
display "n2015 = " %20.6f f23
* f24 = n2016; expected 53.0
quietly summarize value if role == "y2016"
scalar f24 = r(N)
display "n2016 = " %20.6f f24
* f25 = n2017; expected 52.0
quietly summarize value if role == "y2017"
scalar f25 = r(N)
display "n2017 = " %20.6f f25
* f26 = n2018; expected 52.0
quietly summarize value if role == "y2018"
scalar f26 = r(N)
display "n2018 = " %20.6f f26
* f27 = n2019; expected 52.0
quietly summarize value if role == "y2019"
scalar f27 = r(N)
display "n2019 = " %20.6f f27
* f28 = n2020; expected 52.0
quietly summarize value if role == "y2020"
scalar f28 = r(N)
display "n2020 = " %20.6f f28
* f29 = n2021; expected 53.0
quietly summarize value if role == "y2021"
scalar f29 = r(N)
display "n2021 = " %20.6f f29
* f30 = n2022; expected 52.0
quietly summarize value if role == "y2022"
scalar f30 = r(N)
display "n2022 = " %20.6f f30
* f31 = n2023; expected 52.0
quietly summarize value if role == "y2023"
scalar f31 = r(N)
display "n2023 = " %20.6f f31
* f32 = n2024; expected 52.0
quietly summarize value if role == "y2024"
scalar f32 = r(N)
display "n2024 = " %20.6f f32
* f33 = n2025; expected 52.0
quietly summarize value if role == "y2025"
scalar f33 = r(N)
display "n2025 = " %20.6f f33
* f34 = n2026; expected 48.0
quietly summarize value if role == "y2026"
scalar f34 = r(N)
display "n2026 = " %20.6f f34
* f35 = pct25; expected 8.628691353356643
scalar f35 = (f17/f16-1)*100
display "pct25 = " %20.6f f35
* f36 = wk_max; expected 6438.0
quietly summarize value if role == "y2026"
scalar f36 = r(max)
display "wk_max = " %20.6f f36
* f37 = wk_max_at; expected 2026-04-24
quietly summarize value if role == "y2026"
levelsof label if role == "y2026" & value == r(max), local(f37) clean
display "wk_max_at = `f37'"
