* Reprint the figures of question q407 of chain 920 from q407.csv (Stata; not run here).
* How much oil still moves by train, against the years of the oil-train boom?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q407.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = kbbl_2010; expected 5653.0
quietly summarize value if role == "y2010"
scalar f1 = r(sum)
display "kbbl_2010 = " %20.6f f1
* f2 = kbbl_2011; expected 19715.0
quietly summarize value if role == "y2011"
scalar f2 = r(sum)
display "kbbl_2011 = " %20.6f f2
* f3 = kbbl_2012; expected 103620.0
quietly summarize value if role == "y2012"
scalar f3 = r(sum)
display "kbbl_2012 = " %20.6f f3
* f4 = kbbl_2013; expected 214518.0
quietly summarize value if role == "y2013"
scalar f4 = r(sum)
display "kbbl_2013 = " %20.6f f4
* f5 = kbbl_2014; expected 289117.0
quietly summarize value if role == "y2014"
scalar f5 = r(sum)
display "kbbl_2014 = " %20.6f f5
* f6 = kbbl_2015; expected 258058.0
quietly summarize value if role == "y2015"
scalar f6 = r(sum)
display "kbbl_2015 = " %20.6f f6
* f7 = kbbl_2016; expected 137726.0
quietly summarize value if role == "y2016"
scalar f7 = r(sum)
display "kbbl_2016 = " %20.6f f7
* f8 = kbbl_2017; expected 85039.0
quietly summarize value if role == "y2017"
scalar f8 = r(sum)
display "kbbl_2017 = " %20.6f f8
* f9 = kbbl_2018; expected 99852.0
quietly summarize value if role == "y2018"
scalar f9 = r(sum)
display "kbbl_2018 = " %20.6f f9
* f10 = kbbl_2019; expected 125018.0
quietly summarize value if role == "y2019"
scalar f10 = r(sum)
display "kbbl_2019 = " %20.6f f10
* f11 = kbbl_2020; expected 93063.0
quietly summarize value if role == "y2020"
scalar f11 = r(sum)
display "kbbl_2020 = " %20.6f f11
* f12 = kbbl_2021; expected 64842.0
quietly summarize value if role == "y2021"
scalar f12 = r(sum)
display "kbbl_2021 = " %20.6f f12
* f13 = kbbl_2022; expected 52068.0
quietly summarize value if role == "y2022"
scalar f13 = r(sum)
display "kbbl_2022 = " %20.6f f13
* f14 = kbbl_2023; expected 65158.0
quietly summarize value if role == "y2023"
scalar f14 = r(sum)
display "kbbl_2023 = " %20.6f f14
* f15 = kbbl_2024; expected 86534.0
quietly summarize value if role == "y2024"
scalar f15 = r(sum)
display "kbbl_2024 = " %20.6f f15
* f16 = kbbl_2025; expected 77835.0
quietly summarize value if role == "y2025"
scalar f16 = r(sum)
display "kbbl_2025 = " %20.6f f16
* f17 = kbbl_2026; expected 52280.0
quietly summarize value if role == "y2026"
scalar f17 = r(sum)
display "kbbl_2026 = " %20.6f f17
