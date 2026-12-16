* Reprint the figures of question q450 of chain 920 from q450.csv (Stata; not run here).
* How often did the Texas grid add a scarcity charge to its price this year, against the years before?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q450.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rtorpa_hours_2015; expected 2060.0
quietly summarize value if role == "pos_2015"
scalar f1 = r(N)
display "rtorpa_hours_2015 = " %20.6f f1
* f2 = held_2015; expected 8115.0
quietly summarize value if role == "held_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "held_2015 = " %20.6f f2
* f3 = rtorpa_hours_2016; expected 1456.0
quietly summarize value if role == "pos_2016"
scalar f3 = r(N)
display "rtorpa_hours_2016 = " %20.6f f3
* f4 = held_2016; expected 8137.0
quietly summarize value if role == "held_2016"
assert r(N) == 1
scalar f4 = r(mean)
display "held_2016 = " %20.6f f4
* f5 = rtorpa_hours_2017; expected 1478.0
quietly summarize value if role == "pos_2017"
scalar f5 = r(N)
display "rtorpa_hours_2017 = " %20.6f f5
* f6 = held_2017; expected 8116.0
quietly summarize value if role == "held_2017"
assert r(N) == 1
scalar f6 = r(mean)
display "held_2017 = " %20.6f f6
* f7 = rtorpa_hours_2018; expected 1562.0
quietly summarize value if role == "pos_2018"
scalar f7 = r(N)
display "rtorpa_hours_2018 = " %20.6f f7
* f8 = held_2018; expected 8113.0
quietly summarize value if role == "held_2018"
assert r(N) == 1
scalar f8 = r(mean)
display "held_2018 = " %20.6f f8
* f9 = rtorpa_hours_2019; expected 2070.0
quietly summarize value if role == "pos_2019"
scalar f9 = r(N)
display "rtorpa_hours_2019 = " %20.6f f9
* f10 = held_2019; expected 8114.0
quietly summarize value if role == "held_2019"
assert r(N) == 1
scalar f10 = r(mean)
display "held_2019 = " %20.6f f10
* f11 = rtorpa_hours_2020; expected 1470.0
quietly summarize value if role == "pos_2020"
scalar f11 = r(N)
display "rtorpa_hours_2020 = " %20.6f f11
* f12 = held_2020; expected 8142.0
quietly summarize value if role == "held_2020"
assert r(N) == 1
scalar f12 = r(mean)
display "held_2020 = " %20.6f f12
* f13 = rtorpa_hours_2021; expected 1245.0
quietly summarize value if role == "pos_2021"
scalar f13 = r(N)
display "rtorpa_hours_2021 = " %20.6f f13
* f14 = held_2021; expected 8110.0
quietly summarize value if role == "held_2021"
assert r(N) == 1
scalar f14 = r(mean)
display "held_2021 = " %20.6f f14
* f15 = rtorpa_hours_2022; expected 2231.0
quietly summarize value if role == "pos_2022"
scalar f15 = r(N)
display "rtorpa_hours_2022 = " %20.6f f15
* f16 = held_2022; expected 8116.0
quietly summarize value if role == "held_2022"
assert r(N) == 1
scalar f16 = r(mean)
display "held_2022 = " %20.6f f16
* f17 = rtorpa_hours_2023; expected 1468.0
quietly summarize value if role == "pos_2023"
scalar f17 = r(N)
display "rtorpa_hours_2023 = " %20.6f f17
* f18 = held_2023; expected 8117.0
quietly summarize value if role == "held_2023"
assert r(N) == 1
scalar f18 = r(mean)
display "held_2023 = " %20.6f f18
* f19 = rtorpa_hours_2024; expected 429.0
quietly summarize value if role == "pos_2024"
scalar f19 = r(N)
display "rtorpa_hours_2024 = " %20.6f f19
* f20 = held_2024; expected 8139.0
quietly summarize value if role == "held_2024"
assert r(N) == 1
scalar f20 = r(mean)
display "held_2024 = " %20.6f f20
* f21 = rtorpa_hours_2025; expected 193.0
quietly summarize value if role == "pos_2025"
scalar f21 = r(N)
display "rtorpa_hours_2025 = " %20.6f f21
* f22 = held_2025; expected 8114.0
quietly summarize value if role == "held_2025"
assert r(N) == 1
scalar f22 = r(mean)
display "held_2025 = " %20.6f f22
* f23 = rtrdpa_held_2025; expected 641.0
quietly summarize value if role == "rd_2025"
scalar f23 = r(N)
display "rtrdpa_held_2025 = " %20.6f f23
* f24 = rtrdpa_hours_2025; expected 23.0
quietly summarize value if role == "rdpos_2025"
scalar f24 = r(N)
display "rtrdpa_hours_2025 = " %20.6f f24
* f25 = rtrdpa_held_2026; expected 8306.0
quietly summarize value if role == "rd_2026"
scalar f25 = r(N)
display "rtrdpa_held_2026 = " %20.6f f25
* f26 = rtrdpa_hours_2026; expected 1685.0
quietly summarize value if role == "rdpos_2026"
scalar f26 = r(N)
display "rtrdpa_hours_2026 = " %20.6f f26
