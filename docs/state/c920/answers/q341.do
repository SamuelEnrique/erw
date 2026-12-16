* Reprint the figures of question q341 of chain 920 from q341.csv (Stata; not run here).
* Does Hoover Dam make less electricity than it used to, now that Lake Mead is lower?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q341.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_2014; expected 3793847.735
quietly summarize value if role == "h2014"
scalar f1 = r(sum)
display "mwh_2014 = " %20.6f f1
* f2 = mwh_2015; expected 3650497.3865
quietly summarize value if role == "h2015"
scalar f2 = r(sum)
display "mwh_2015 = " %20.6f f2
* f3 = mwh_2016; expected 3566733.4869999997
quietly summarize value if role == "h2016"
scalar f3 = r(sum)
display "mwh_2016 = " %20.6f f3
* f4 = mwh_2017; expected 3392147.272
quietly summarize value if role == "h2017"
scalar f4 = r(sum)
display "mwh_2017 = " %20.6f f4
* f5 = mwh_2018; expected 3541190.958
quietly summarize value if role == "h2018"
scalar f5 = r(sum)
display "mwh_2018 = " %20.6f f5
* f6 = mwh_2019; expected 3331916.86
quietly summarize value if role == "h2019"
scalar f6 = r(sum)
display "mwh_2019 = " %20.6f f6
* f7 = mwh_2020; expected 3449085.477
quietly summarize value if role == "h2020"
scalar f7 = r(sum)
display "mwh_2020 = " %20.6f f7
* f8 = mwh_2021; expected 3495009.739
quietly summarize value if role == "h2021"
scalar f8 = r(sum)
display "mwh_2021 = " %20.6f f8
* f9 = mwh_2022; expected 3138928.576
quietly summarize value if role == "h2022"
scalar f9 = r(sum)
display "mwh_2022 = " %20.6f f9
* f10 = mwh_2023; expected 2704771.5640000002
quietly summarize value if role == "h2023"
scalar f10 = r(sum)
display "mwh_2023 = " %20.6f f10
* f11 = mwh_2024; expected 2943268.658
quietly summarize value if role == "h2024"
scalar f11 = r(sum)
display "mwh_2024 = " %20.6f f11
* f12 = ytd_2014; expected 3336509.925
quietly summarize value if role == "ytd2014"
scalar f12 = r(sum)
display "ytd_2014 = " %20.6f f12
* f13 = ytd_2015; expected 3166081.0765
quietly summarize value if role == "ytd2015"
scalar f13 = r(sum)
display "ytd_2015 = " %20.6f f13
* f14 = ytd_2016; expected 3071179.711
quietly summarize value if role == "ytd2016"
scalar f14 = r(sum)
display "ytd_2016 = " %20.6f f14
* f15 = ytd_2017; expected 2870732.319
quietly summarize value if role == "ytd2017"
scalar f15 = r(sum)
display "ytd_2017 = " %20.6f f15
* f16 = ytd_2018; expected 3097705.365
quietly summarize value if role == "ytd2018"
scalar f16 = r(sum)
display "ytd_2018 = " %20.6f f16
* f17 = ytd_2019; expected 3030649.835
quietly summarize value if role == "ytd2019"
scalar f17 = r(sum)
display "ytd_2019 = " %20.6f f17
* f18 = ytd_2020; expected 2984424.129
quietly summarize value if role == "ytd2020"
scalar f18 = r(sum)
display "ytd_2020 = " %20.6f f18
* f19 = ytd_2021; expected 3070048.494
quietly summarize value if role == "ytd2021"
scalar f19 = r(sum)
display "ytd_2021 = " %20.6f f19
* f20 = ytd_2022; expected 2733459.86
quietly summarize value if role == "ytd2022"
scalar f20 = r(sum)
display "ytd_2022 = " %20.6f f20
* f21 = ytd_2023; expected 2374629.937
quietly summarize value if role == "ytd2023"
scalar f21 = r(sum)
display "ytd_2023 = " %20.6f f21
* f22 = ytd_2024; expected 2596386.371
quietly summarize value if role == "ytd2024"
scalar f22 = r(sum)
display "ytd_2024 = " %20.6f f22
* f23 = ytd_2025; expected 2488328.503
quietly summarize value if role == "ytd2025"
scalar f23 = r(sum)
display "ytd_2025 = " %20.6f f23
* f24 = lake_2000; expected 1204.2214196448087
quietly summarize value if role == "lake2000"
scalar f24 = r(mean)
display "lake_2000 = " %20.6f f24
* f25 = lake_2014; expected 1090.7389863013698
quietly summarize value if role == "lake2014"
scalar f25 = r(mean)
display "lake_2014 = " %20.6f f25
* f26 = lake_2015; expected 1080.706591780822
quietly summarize value if role == "lake2015"
scalar f26 = r(mean)
display "lake_2015 = " %20.6f f26
* f27 = lake_2016; expected 1077.2231967213115
quietly summarize value if role == "lake2016"
scalar f27 = r(mean)
display "lake_2016 = " %20.6f f27
* f28 = lake_2017; expected 1083.0446301369861
quietly summarize value if role == "lake2017"
scalar f28 = r(mean)
display "lake_2017 = " %20.6f f28
* f29 = lake_2018; expected 1081.5672602739726
quietly summarize value if role == "lake2018"
scalar f29 = r(mean)
display "lake_2018 = " %20.6f f29
* f30 = lake_2019; expected 1085.4642191780822
quietly summarize value if role == "lake2019"
scalar f30 = r(mean)
display "lake_2019 = " %20.6f f30
* f31 = lake_2020; expected 1088.781931693989
quietly summarize value if role == "lake2020"
scalar f31 = r(mean)
display "lake_2020 = " %20.6f f31
* f32 = lake_2021; expected 1074.0116493150683
quietly summarize value if role == "lake2021"
scalar f32 = r(mean)
display "lake_2021 = " %20.6f f32
* f33 = lake_2022; expected 1051.1153643835617
quietly summarize value if role == "lake2022"
scalar f33 = r(mean)
display "lake_2022 = " %20.6f f33
* f34 = lake_2023; expected 1056.6056931506848
quietly summarize value if role == "lake2023"
scalar f34 = r(mean)
display "lake_2023 = " %20.6f f34
* f35 = lake_2024; expected 1066.9027609289617
quietly summarize value if role == "lake2024"
scalar f35 = r(mean)
display "lake_2024 = " %20.6f f35
* f36 = lake_2025; expected 1060.1016712328767
quietly summarize value if role == "lake2025"
scalar f36 = r(mean)
display "lake_2025 = " %20.6f f36
