* Reprint the figures of question q404 of chain 920 from q404.csv (Stata; not run here).
* Are the rivers running higher or lower than usual this December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q404.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = cfs_06342500_2015; expected 13209.09090909091
quietly summarize value if role == "q06342500_2015"
scalar f1 = r(mean)
display "cfs_06342500_2015 = " %20.6f f1
* f2 = cfs_06342500_2016; expected 13786.363636363636
quietly summarize value if role == "q06342500_2016"
scalar f2 = r(mean)
display "cfs_06342500_2016 = " %20.6f f2
* f3 = cfs_06342500_2017; expected 17827.272727272728
quietly summarize value if role == "q06342500_2017"
scalar f3 = r(mean)
display "cfs_06342500_2017 = " %20.6f f3
* f4 = cfs_06342500_2018; expected 30290.909090909092
quietly summarize value if role == "q06342500_2018"
scalar f4 = r(mean)
display "cfs_06342500_2018 = " %20.6f f4
* f5 = cfs_06342500_2019; expected 47195.454545454544
quietly summarize value if role == "q06342500_2019"
scalar f5 = r(mean)
display "cfs_06342500_2019 = " %20.6f f5
* f6 = cfs_06342500_2020; expected 14181.818181818182
quietly summarize value if role == "q06342500_2020"
scalar f6 = r(mean)
display "cfs_06342500_2020 = " %20.6f f6
* f7 = cfs_06342500_2021; expected 13772.727272727272
quietly summarize value if role == "q06342500_2021"
scalar f7 = r(mean)
display "cfs_06342500_2021 = " %20.6f f7
* f8 = cfs_06342500_2022; expected 14045.454545454546
quietly summarize value if role == "q06342500_2022"
scalar f8 = r(mean)
display "cfs_06342500_2022 = " %20.6f f8
* f9 = cfs_06342500_2023; expected 17804.545454545456
quietly summarize value if role == "q06342500_2023"
scalar f9 = r(mean)
display "cfs_06342500_2023 = " %20.6f f9
* f10 = cfs_06342500_2024; expected 13545.454545454546
quietly summarize value if role == "q06342500_2024"
scalar f10 = r(mean)
display "cfs_06342500_2024 = " %20.6f f10
* f11 = cfs_06342500_2025; expected 14390.90909090909
quietly summarize value if role == "q06342500_2025"
scalar f11 = r(mean)
display "cfs_06342500_2025 = " %20.6f f11
* f12 = cfs_06342500_2026; expected 12900.0
quietly summarize value if role == "q06342500_2026"
scalar f12 = r(mean)
display "cfs_06342500_2026 = " %20.6f f12
* f13 = cfs_11370500_2015; expected 6742.727272727273
quietly summarize value if role == "q11370500_2015"
scalar f13 = r(mean)
display "cfs_11370500_2015 = " %20.6f f13
* f14 = cfs_11370500_2016; expected 7117.272727272727
quietly summarize value if role == "q11370500_2016"
scalar f14 = r(mean)
display "cfs_11370500_2016 = " %20.6f f14
* f15 = cfs_11370500_2017; expected 8054.545454545455
quietly summarize value if role == "q11370500_2017"
scalar f15 = r(mean)
display "cfs_11370500_2017 = " %20.6f f15
* f16 = cfs_11370500_2018; expected 7486.818181818182
quietly summarize value if role == "q11370500_2018"
scalar f16 = r(mean)
display "cfs_11370500_2018 = " %20.6f f16
* f17 = cfs_11370500_2019; expected 7252.727272727273
quietly summarize value if role == "q11370500_2019"
scalar f17 = r(mean)
display "cfs_11370500_2019 = " %20.6f f17
* f18 = cfs_11370500_2020; expected 6276.818181818182
quietly summarize value if role == "q11370500_2020"
scalar f18 = r(mean)
display "cfs_11370500_2020 = " %20.6f f18
* f19 = cfs_11370500_2021; expected 6775.909090909091
quietly summarize value if role == "q11370500_2021"
scalar f19 = r(mean)
display "cfs_11370500_2021 = " %20.6f f19
* f20 = cfs_11370500_2022; expected 3891.818181818182
quietly summarize value if role == "q11370500_2022"
scalar f20 = r(mean)
display "cfs_11370500_2022 = " %20.6f f20
* f21 = cfs_11370500_2023; expected 6405.909090909091
quietly summarize value if role == "q11370500_2023"
scalar f21 = r(mean)
display "cfs_11370500_2023 = " %20.6f f21
* f22 = cfs_11370500_2024; expected 6658.181818181818
quietly summarize value if role == "q11370500_2024"
scalar f22 = r(mean)
display "cfs_11370500_2024 = " %20.6f f22
* f23 = cfs_11370500_2025; expected 7249.545454545455
quietly summarize value if role == "q11370500_2025"
scalar f23 = r(mean)
display "cfs_11370500_2025 = " %20.6f f23
* f24 = cfs_11370500_2026; expected 6047.272727272727
quietly summarize value if role == "q11370500_2026"
scalar f24 = r(mean)
display "cfs_11370500_2026 = " %20.6f f24
