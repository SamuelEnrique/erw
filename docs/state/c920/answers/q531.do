* Reprint the figures of question q531 of chain 920 from q531.csv (Stata; not run here).
* What does a large solar farm cost to build now, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q531.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lcoe_n_2010; expected 10.0
quietly summarize value if role == "lcoe_2010"
scalar f1 = r(N)
display "lcoe_n_2010 = " %20.6f f1
* f2 = lcoe_n_2011; expected 29.0
quietly summarize value if role == "lcoe_2011"
scalar f2 = r(N)
display "lcoe_n_2011 = " %20.6f f2
* f3 = lcoe_n_2012; expected 41.0
quietly summarize value if role == "lcoe_2012"
scalar f3 = r(N)
display "lcoe_n_2012 = " %20.6f f3
* f4 = lcoe_n_2013; expected 38.0
quietly summarize value if role == "lcoe_2013"
scalar f4 = r(N)
display "lcoe_n_2013 = " %20.6f f4
* f5 = lcoe_n_2014; expected 63.0
quietly summarize value if role == "lcoe_2014"
scalar f5 = r(N)
display "lcoe_n_2014 = " %20.6f f5
* f6 = lcoe_n_2015; expected 87.0
quietly summarize value if role == "lcoe_2015"
scalar f6 = r(N)
display "lcoe_n_2015 = " %20.6f f6
* f7 = lcoe_n_2016; expected 147.0
quietly summarize value if role == "lcoe_2016"
scalar f7 = r(N)
display "lcoe_n_2016 = " %20.6f f7
* f8 = lcoe_n_2017; expected 163.0
quietly summarize value if role == "lcoe_2017"
scalar f8 = r(N)
display "lcoe_n_2017 = " %20.6f f8
* f9 = lcoe_n_2018; expected 94.0
quietly summarize value if role == "lcoe_2018"
scalar f9 = r(N)
display "lcoe_n_2018 = " %20.6f f9
* f10 = lcoe_n_2019; expected 102.0
quietly summarize value if role == "lcoe_2019"
scalar f10 = r(N)
display "lcoe_n_2019 = " %20.6f f10
* f11 = lcoe_n_2020; expected 157.0
quietly summarize value if role == "lcoe_2020"
scalar f11 = r(N)
display "lcoe_n_2020 = " %20.6f f11
* f12 = lcoe_n_2021; expected 129.0
quietly summarize value if role == "lcoe_2021"
scalar f12 = r(N)
display "lcoe_n_2021 = " %20.6f f12
* f13 = lcoe_n_2022; expected 139.0
quietly summarize value if role == "lcoe_2022"
scalar f13 = r(N)
display "lcoe_n_2022 = " %20.6f f13
* f14 = lcoe_n_2023; expected 197.0
quietly summarize value if role == "lcoe_2023"
scalar f14 = r(N)
display "lcoe_n_2023 = " %20.6f f14
* f15 = lcoe_n_2024; expected 227.0
quietly summarize value if role == "lcoe_2024"
scalar f15 = r(N)
display "lcoe_n_2024 = " %20.6f f15
* f16 = ppa_n_2024; expected 30.0
quietly summarize value if role == "ppa_2024"
scalar f16 = r(N)
display "ppa_n_2024 = " %20.6f f16
* f17 = ppa_n_2014; expected 25.0
quietly summarize value if role == "ppa_2014"
scalar f17 = r(N)
display "ppa_n_2014 = " %20.6f f17
