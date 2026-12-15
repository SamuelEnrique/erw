* Reprint the figures of question q183 of chain 920 from q183.csv (Stata; not run here).
* Does the country spend more on electricity at home than on gasoline?
* The csv's first 15 lines are its provenance comment; its header is line 16.
import delimited using "q183.csv", clear varnames(16) rowrange(17) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = es17; expected 794725568.15
quietly summarize value if role == "es17"
scalar f1 = r(sum)
display "es17 = " %20.6f f1
* f2 = es26; expected 892348586.11
quietly summarize value if role == "es26"
scalar f2 = r(sum)
display "es26 = " %20.6f f2
* f3 = gq17; expected 1970527.0
quietly summarize value if role == "gq17"
scalar f3 = r(sum)
display "gq17 = " %20.6f f3
* f4 = gq26; expected 1858505.0
quietly summarize value if role == "gq26"
scalar f4 = r(sum)
display "gq26 = " %20.6f f4
* f5 = kwh_2017; expected 794725568.15
quietly summarize value if role == "kwh_2017"
scalar f5 = r(sum)
display "kwh_2017 = " %20.6f f5
* f6 = gal_2017; expected 1970527.0
quietly summarize value if role == "gal_2017"
scalar f6 = r(sum)
display "gal_2017 = " %20.6f f6
* f7 = kwh_2018; expected 852667659.05
quietly summarize value if role == "kwh_2018"
scalar f7 = r(sum)
display "kwh_2018 = " %20.6f f7
* f8 = gal_2018; expected 1976023.0
quietly summarize value if role == "gal_2018"
scalar f8 = r(sum)
display "gal_2018 = " %20.6f f8
* f9 = kwh_2019; expected 827110919.6700001
quietly summarize value if role == "kwh_2019"
scalar f9 = r(sum)
display "kwh_2019 = " %20.6f f9
* f10 = gal_2019; expected 1974206.0
quietly summarize value if role == "gal_2019"
scalar f10 = r(sum)
display "gal_2019 = " %20.6f f10
* f11 = kwh_2020; expected 842906374.19
quietly summarize value if role == "kwh_2020"
scalar f11 = r(sum)
display "kwh_2020 = " %20.6f f11
* f12 = gal_2020; expected 1684168.0
quietly summarize value if role == "gal_2020"
scalar f12 = r(sum)
display "gal_2020 = " %20.6f f12
* f13 = kwh_2021; expected 859305120.38
quietly summarize value if role == "kwh_2021"
scalar f13 = r(sum)
display "kwh_2021 = " %20.6f f13
* f14 = gal_2021; expected 1839375.0
quietly summarize value if role == "gal_2021"
scalar f14 = r(sum)
display "gal_2021 = " %20.6f f14
* f15 = kwh_2022; expected 885374405.76
quietly summarize value if role == "kwh_2022"
scalar f15 = r(sum)
display "kwh_2022 = " %20.6f f15
* f16 = gal_2022; expected 1863347.0
quietly summarize value if role == "gal_2022"
scalar f16 = r(sum)
display "gal_2022 = " %20.6f f16
* f17 = kwh_2023; expected 831620663.7
quietly summarize value if role == "kwh_2023"
scalar f17 = r(sum)
display "kwh_2023 = " %20.6f f17
* f18 = gal_2023; expected 1890983.0
quietly summarize value if role == "gal_2023"
scalar f18 = r(sum)
display "gal_2023 = " %20.6f f18
* f19 = kwh_2024; expected 866066213.19
quietly summarize value if role == "kwh_2024"
scalar f19 = r(sum)
display "kwh_2024 = " %20.6f f19
* f20 = gal_2024; expected 1907192.0
quietly summarize value if role == "gal_2024"
scalar f20 = r(sum)
display "gal_2024 = " %20.6f f20
* f21 = kwh_2025; expected 897378698.75
quietly summarize value if role == "kwh_2025"
scalar f21 = r(sum)
display "kwh_2025 = " %20.6f f21
* f22 = gal_2025; expected 1891127.0
quietly summarize value if role == "gal_2025"
scalar f22 = r(sum)
display "gal_2025 = " %20.6f f22
* f23 = kwh_2026; expected 892348586.11
quietly summarize value if role == "kwh_2026"
scalar f23 = r(sum)
display "kwh_2026 = " %20.6f f23
* f24 = gal_2026; expected 1858505.0
quietly summarize value if role == "gal_2026"
scalar f24 = r(sum)
display "gal_2026 = " %20.6f f24
