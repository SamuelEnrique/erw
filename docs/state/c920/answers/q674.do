* Reprint the figures of question q674 of chain 920 from q674.csv (Stata; not run here).
* How many utilities sell electricity in America, and how many of them serve fewer than a thousand customers?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q674.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = utilities_2015; expected 2273.0
quietly summarize value if role == "utilities_2015"
assert r(N) == 1
scalar f1 = r(mean)
display "utilities_2015 = " %20.6f f1
* f2 = utilities_2016; expected 2280.0
quietly summarize value if role == "utilities_2016"
assert r(N) == 1
scalar f2 = r(mean)
display "utilities_2016 = " %20.6f f2
* f3 = utilities_2017; expected 2290.0
quietly summarize value if role == "utilities_2017"
assert r(N) == 1
scalar f3 = r(mean)
display "utilities_2017 = " %20.6f f3
* f4 = utilities_2018; expected 2296.0
quietly summarize value if role == "utilities_2018"
assert r(N) == 1
scalar f4 = r(mean)
display "utilities_2018 = " %20.6f f4
* f5 = utilities_2019; expected 3339.0
quietly summarize value if role == "utilities_2019"
assert r(N) == 1
scalar f5 = r(mean)
display "utilities_2019 = " %20.6f f5
* f6 = utilities_2020; expected 1696.0
quietly summarize value if role == "utilities_2020"
assert r(N) == 1
scalar f6 = r(mean)
display "utilities_2020 = " %20.6f f6
* f7 = utilities_2021; expected 1698.0
quietly summarize value if role == "utilities_2021"
assert r(N) == 1
scalar f7 = r(mean)
display "utilities_2021 = " %20.6f f7
* f8 = utilities_2022; expected 1704.0
quietly summarize value if role == "utilities_2022"
assert r(N) == 1
scalar f8 = r(mean)
display "utilities_2022 = " %20.6f f8
* f9 = utilities_2023; expected 1717.0
quietly summarize value if role == "utilities_2023"
assert r(N) == 1
scalar f9 = r(mean)
display "utilities_2023 = " %20.6f f9
* f10 = utilities_2024; expected 1703.0
quietly summarize value if role == "utilities_2024"
assert r(N) == 1
scalar f10 = r(mean)
display "utilities_2024 = " %20.6f f10
* f11 = utilities_2025; expected 1720.0
quietly summarize value if role == "utilities_2025"
assert r(N) == 1
scalar f11 = r(mean)
display "utilities_2025 = " %20.6f f11
