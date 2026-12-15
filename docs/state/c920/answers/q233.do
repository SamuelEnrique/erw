* Reprint the figures of question q233 of chain 920 from q233.csv (Stata; not run here).
* Does the US ship more natural gas abroad by sea than all its homes burn?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q233.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = lng_2016; expected 186840.0
quietly summarize value if role == "l2016"
scalar f1 = r(sum)
display "lng_2016 = " %20.6f f1
* f2 = home_2016; expected 4346587.0
quietly summarize value if role == "h2016"
scalar f2 = r(sum)
display "home_2016 = " %20.6f f2
* f3 = lng_over_home_2016; expected 0.042985450423516196
scalar f3 = f1/f2
display "lng_over_home_2016 = " %20.6f f3
* f4 = lng_2017; expected 707542.0
quietly summarize value if role == "l2017"
scalar f4 = r(sum)
display "lng_2017 = " %20.6f f4
* f5 = home_2017; expected 4413323.0
quietly summarize value if role == "h2017"
scalar f5 = r(sum)
display "home_2017 = " %20.6f f5
* f6 = lng_over_home_2017; expected 0.1603195596606004
scalar f6 = f4/f5
display "lng_over_home_2017 = " %20.6f f6
* f7 = lng_2018; expected 1083118.0
quietly summarize value if role == "l2018"
scalar f7 = r(sum)
display "lng_2018 = " %20.6f f7
* f8 = home_2018; expected 4997554.0
quietly summarize value if role == "h2018"
scalar f8 = r(sum)
display "home_2018 = " %20.6f f8
* f9 = lng_over_home_2018; expected 0.21672962413212543
scalar f9 = f7/f8
display "lng_over_home_2018 = " %20.6f f9
* f10 = lng_2019; expected 1819547.0
quietly summarize value if role == "l2019"
scalar f10 = r(sum)
display "lng_2019 = " %20.6f f10
* f11 = home_2019; expected 5018519.0
quietly summarize value if role == "h2019"
scalar f11 = r(sum)
display "home_2019 = " %20.6f f11
* f12 = lng_over_home_2019; expected 0.3625665261006285
scalar f12 = f10/f11
display "lng_over_home_2019 = " %20.6f f12
* f13 = lng_2020; expected 2389964.0
quietly summarize value if role == "l2020"
scalar f13 = r(sum)
display "lng_2020 = " %20.6f f13
* f14 = home_2020; expected 4674457.0
quietly summarize value if role == "h2020"
scalar f14 = r(sum)
display "home_2020 = " %20.6f f14
* f15 = lng_over_home_2020; expected 0.511281631214064
scalar f15 = f13/f14
display "lng_over_home_2020 = " %20.6f f15
* f16 = lng_2021; expected 3560818.0
quietly summarize value if role == "l2021"
scalar f16 = r(sum)
display "lng_2021 = " %20.6f f16
* f17 = home_2021; expected 4716660.0
quietly summarize value if role == "h2021"
scalar f17 = r(sum)
display "home_2021 = " %20.6f f17
* f18 = lng_over_home_2021; expected 0.7549448126428447
scalar f18 = f16/f17
display "lng_over_home_2021 = " %20.6f f18
* f19 = lng_2022; expected 3865643.0
quietly summarize value if role == "l2022"
scalar f19 = r(sum)
display "lng_2022 = " %20.6f f19
* f20 = home_2022; expected 4964255.0
quietly summarize value if role == "h2022"
scalar f20 = r(sum)
display "home_2022 = " %20.6f f20
* f21 = lng_over_home_2022; expected 0.7786954940872296
scalar f21 = f19/f20
display "lng_over_home_2022 = " %20.6f f21
* f22 = lng_2023; expected 4343026.0
quietly summarize value if role == "l2023"
scalar f22 = r(sum)
display "lng_2023 = " %20.6f f22
* f23 = home_2023; expected 4524344.0
quietly summarize value if role == "h2023"
scalar f23 = r(sum)
display "home_2023 = " %20.6f f23
* f24 = lng_over_home_2023; expected 0.9599239138314859
scalar f24 = f22/f23
display "lng_over_home_2023 = " %20.6f f24
* f25 = lng_2024; expected 4367171.0
quietly summarize value if role == "l2024"
scalar f25 = r(sum)
display "lng_2024 = " %20.6f f25
* f26 = home_2024; expected 4389002.0
quietly summarize value if role == "h2024"
scalar f26 = r(sum)
display "home_2024 = " %20.6f f26
* f27 = lng_over_home_2024; expected 0.9950259762925604
scalar f27 = f25/f26
display "lng_over_home_2024 = " %20.6f f27
* f28 = lng_2025; expected 5508984.0
quietly summarize value if role == "l2025"
scalar f28 = r(sum)
display "lng_2025 = " %20.6f f28
* f29 = home_2025; expected 4842571.0
quietly summarize value if role == "h2025"
scalar f29 = r(sum)
display "home_2025 = " %20.6f f29
* f30 = lng_over_home_2025; expected 1.1376155352187918
scalar f30 = f28/f29
display "lng_over_home_2025 = " %20.6f f30
* f31 = lng_jan_2025; expected 3008259.0
quietly summarize value if role == "lj2025"
scalar f31 = r(sum)
display "lng_jan_2025 = " %20.6f f31
* f32 = home_jan_2025; expected 3115009.0
quietly summarize value if role == "hj2025"
scalar f32 = r(sum)
display "home_jan_2025 = " %20.6f f32
* f33 = lng_over_home_jan_2025; expected 0.965730436091838
scalar f33 = f31/f32
display "lng_over_home_jan_2025 = " %20.6f f33
* f34 = lng_jan_2026; expected 3686303.0
quietly summarize value if role == "lj2026"
scalar f34 = r(sum)
display "lng_jan_2026 = " %20.6f f34
* f35 = home_jan_2026; expected 2886921.0
quietly summarize value if role == "hj2026"
scalar f35 = r(sum)
display "home_jan_2026 = " %20.6f f35
* f36 = lng_over_home_jan_2026; expected 1.2768977744801469
scalar f36 = f34/f35
display "lng_over_home_jan_2026 = " %20.6f f36
