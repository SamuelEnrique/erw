* Reprint the figures of question q581 of chain 920 from q581.csv (Stata; not run here).
* How much more gas does Britain use in the winter quarter than in the summer quarter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q581.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = d_q1_2017; expected 290287910.0
quietly summarize value if role == "q1_2017"
assert r(N) == 1
scalar f1 = r(mean)
display "d_q1_2017 = " %20.6f f1
* f2 = d_q3_2016; expected 139763840.0
quietly summarize value if role == "q3_2016"
assert r(N) == 1
scalar f2 = r(mean)
display "d_q3_2016 = " %20.6f f2
* f3 = ratio_q1_2017_q3_2016; expected 2.0769886545761764
scalar f3 = f1/f2
display "ratio_q1_2017_q3_2016 = " %20.6f f3
* f4 = d_q1_2018; expected 314115410.0
quietly summarize value if role == "q1_2018"
assert r(N) == 1
scalar f4 = r(mean)
display "d_q1_2018 = " %20.6f f4
* f5 = d_q3_2017; expected 143061480.0
quietly summarize value if role == "q3_2017"
assert r(N) == 1
scalar f5 = r(mean)
display "d_q3_2017 = " %20.6f f5
* f6 = ratio_q1_2018_q3_2017; expected 2.195667275356022
scalar f6 = f4/f5
display "ratio_q1_2018_q3_2017 = " %20.6f f6
* f7 = d_q1_2019; expected 281865800.0
quietly summarize value if role == "q1_2019"
assert r(N) == 1
scalar f7 = r(mean)
display "d_q1_2019 = " %20.6f f7
* f8 = d_q3_2018; expected 140026910.0
quietly summarize value if role == "q3_2018"
assert r(N) == 1
scalar f8 = r(mean)
display "d_q3_2018 = " %20.6f f8
* f9 = ratio_q1_2019_q3_2018; expected 2.0129402269892265
scalar f9 = f7/f8
display "ratio_q1_2019_q3_2018 = " %20.6f f9
* f10 = d_q1_2020; expected 267299480.0
quietly summarize value if role == "q1_2020"
assert r(N) == 1
scalar f10 = r(mean)
display "d_q1_2020 = " %20.6f f10
* f11 = d_q3_2019; expected 131631410.0
quietly summarize value if role == "q3_2019"
assert r(N) == 1
scalar f11 = r(mean)
display "d_q3_2019 = " %20.6f f11
* f12 = ratio_q1_2020_q3_2019; expected 2.0306663888201153
scalar f12 = f10/f11
display "ratio_q1_2020_q3_2019 = " %20.6f f12
* f13 = d_q1_2021; expected 289709680.0
quietly summarize value if role == "q1_2021"
assert r(N) == 1
scalar f13 = r(mean)
display "d_q1_2021 = " %20.6f f13
* f14 = d_q3_2020; expected 141413030.0
quietly summarize value if role == "q3_2020"
assert r(N) == 1
scalar f14 = r(mean)
display "d_q3_2020 = " %20.6f f14
* f15 = ratio_q1_2021_q3_2020; expected 2.048677409712528
scalar f15 = f13/f14
display "ratio_q1_2021_q3_2020 = " %20.6f f15
* f16 = d_q1_2022; expected 262086710.0
quietly summarize value if role == "q1_2022"
assert r(N) == 1
scalar f16 = r(mean)
display "d_q1_2022 = " %20.6f f16
* f17 = d_q3_2021; expected 131539630.0
quietly summarize value if role == "q3_2021"
assert r(N) == 1
scalar f17 = r(mean)
display "d_q3_2021 = " %20.6f f17
* f18 = ratio_q1_2022_q3_2021; expected 1.9924543652737963
scalar f18 = f16/f17
display "ratio_q1_2022_q3_2021 = " %20.6f f18
* f19 = d_q1_2023; expected 241420420.0
quietly summarize value if role == "q1_2023"
assert r(N) == 1
scalar f19 = r(mean)
display "d_q1_2023 = " %20.6f f19
* f20 = d_q3_2022; expected 139298940.0
quietly summarize value if role == "q3_2022"
assert r(N) == 1
scalar f20 = r(mean)
display "d_q3_2022 = " %20.6f f20
* f21 = ratio_q1_2023_q3_2022; expected 1.7331102447728604
scalar f21 = f19/f20
display "ratio_q1_2023_q3_2022 = " %20.6f f21
* f22 = d_q1_2024; expected 236915230.0
quietly summarize value if role == "q1_2024"
assert r(N) == 1
scalar f22 = r(mean)
display "d_q1_2024 = " %20.6f f22
* f23 = d_q3_2023; expected 116240500.0
quietly summarize value if role == "q3_2023"
assert r(N) == 1
scalar f23 = r(mean)
display "d_q3_2023 = " %20.6f f23
* f24 = ratio_q1_2024_q3_2023; expected 2.0381470313703054
scalar f24 = f22/f23
display "ratio_q1_2024_q3_2023 = " %20.6f f24
* f25 = d_q1_2025; expected 252444350.0
quietly summarize value if role == "q1_2025"
assert r(N) == 1
scalar f25 = r(mean)
display "d_q1_2025 = " %20.6f f25
* f26 = d_q3_2024; expected 105358430.0
quietly summarize value if role == "q3_2024"
assert r(N) == 1
scalar f26 = r(mean)
display "d_q3_2024 = " %20.6f f26
* f27 = ratio_q1_2025_q3_2024; expected 2.39605269364777
scalar f27 = f25/f26
display "ratio_q1_2025_q3_2024 = " %20.6f f27
* f28 = d_q1_2026; expected 235879070.0
quietly summarize value if role == "q1_2026"
assert r(N) == 1
scalar f28 = r(mean)
display "d_q1_2026 = " %20.6f f28
* f29 = d_q3_2025; expected 104316510.0
quietly summarize value if role == "q3_2025"
assert r(N) == 1
scalar f29 = r(mean)
display "d_q3_2025 = " %20.6f f29
* f30 = ratio_q1_2026_q3_2025; expected 2.2611863644594705
scalar f30 = f28/f29
display "ratio_q1_2026_q3_2025 = " %20.6f f30
* f31 = demand_mwh_2026q1; expected 235879070.0
quietly summarize value if role == "q1_2026"
assert r(N) == 1
scalar f31 = r(mean)
display "demand_mwh_2026q1 = " %20.6f f31
* f32 = demand_mwh_2025q3; expected 104316510.0
quietly summarize value if role == "q3_2025"
assert r(N) == 1
scalar f32 = r(mean)
display "demand_mwh_2025q3 = " %20.6f f32
* f33 = domestic_mwh_2026q1; expected 109125810.0
quietly summarize value if role == "dom_q1_2026"
assert r(N) == 1
scalar f33 = r(mean)
display "domestic_mwh_2026q1 = " %20.6f f33
* f34 = domestic_mwh_2025q3; expected 19636300.0
quietly summarize value if role == "dom_q3_2025"
assert r(N) == 1
scalar f34 = r(mean)
display "domestic_mwh_2025q3 = " %20.6f f34
* f35 = domestic_ratio_2026q1_2025q3; expected 5.5573509266002254
scalar f35 = f33/f34
display "domestic_ratio_2026q1_2025q3 = " %20.6f f35
