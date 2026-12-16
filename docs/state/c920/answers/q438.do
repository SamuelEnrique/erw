* Reprint the figures of question q438 of chain 920 from q438.csv (Stata; not run here).
* How many times did California ask people to cut their power use this year, and how much did they cut?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q438.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = alert_days_2018; expected 2.0
quietly summarize value if role == "d2018"
scalar f1 = r(N)
display "alert_days_2018 = " %20.6f f1
* f2 = year_reduction_mwh_2018; expected -14447.981755
quietly summarize value if role == "year_reduction_mwh2018"
assert r(N) == 1
scalar f2 = r(mean)
display "year_reduction_mwh_2018 = " %20.6f f2
* f3 = year_reduction_pct_2018; expected -4.214832
quietly summarize value if role == "year_reduction_pct2018"
assert r(N) == 1
scalar f3 = r(mean)
display "year_reduction_pct_2018 = " %20.6f f3
* f4 = alert_days_2019; expected 2.0
quietly summarize value if role == "d2019"
scalar f4 = r(N)
display "alert_days_2019 = " %20.6f f4
* f5 = year_reduction_mwh_2019; expected -12697.841498
quietly summarize value if role == "year_reduction_mwh2019"
assert r(N) == 1
scalar f5 = r(mean)
display "year_reduction_mwh_2019 = " %20.6f f5
* f6 = year_reduction_pct_2019; expected -2.872008
quietly summarize value if role == "year_reduction_pct2019"
assert r(N) == 1
scalar f6 = r(mean)
display "year_reduction_pct_2019 = " %20.6f f6
* f7 = alert_days_2020; expected 11.0
quietly summarize value if role == "d2020"
scalar f7 = r(N)
display "alert_days_2020 = " %20.6f f7
* f8 = year_reduction_mwh_2020; expected 7299.545707
quietly summarize value if role == "year_reduction_mwh2020"
assert r(N) == 1
scalar f8 = r(mean)
display "year_reduction_mwh_2020 = " %20.6f f8
* f9 = year_reduction_pct_2020; expected 0.243547
quietly summarize value if role == "year_reduction_pct2020"
assert r(N) == 1
scalar f9 = r(mean)
display "year_reduction_pct_2020 = " %20.6f f9
* f10 = alert_days_2021; expected 8.0
quietly summarize value if role == "d2021"
scalar f10 = r(N)
display "alert_days_2021 = " %20.6f f10
* f11 = year_reduction_mwh_2021; expected -1898.545815
quietly summarize value if role == "year_reduction_mwh2021"
assert r(N) == 1
scalar f11 = r(mean)
display "year_reduction_mwh_2021 = " %20.6f f11
* f12 = year_reduction_pct_2021; expected -0.130941
quietly summarize value if role == "year_reduction_pct2021"
assert r(N) == 1
scalar f12 = r(mean)
display "year_reduction_pct_2021 = " %20.6f f12
* f13 = alert_days_2022; expected 11.0
quietly summarize value if role == "d2022"
scalar f13 = r(N)
display "alert_days_2022 = " %20.6f f13
* f14 = year_reduction_mwh_2022; expected -37495.281257
quietly summarize value if role == "year_reduction_mwh2022"
assert r(N) == 1
scalar f14 = r(mean)
display "year_reduction_mwh_2022 = " %20.6f f14
* f15 = year_reduction_pct_2022; expected -1.459566
quietly summarize value if role == "year_reduction_pct2022"
assert r(N) == 1
scalar f15 = r(mean)
display "year_reduction_pct_2022 = " %20.6f f15
* f16 = alert_days_2023; expected 3.0
quietly summarize value if role == "d2023"
scalar f16 = r(N)
display "alert_days_2023 = " %20.6f f16
* f17 = year_reduction_mwh_2023; expected -26516.299023
quietly summarize value if role == "year_reduction_mwh2023"
assert r(N) == 1
scalar f17 = r(mean)
display "year_reduction_mwh_2023 = " %20.6f f17
* f18 = year_reduction_pct_2023; expected -5.69143
quietly summarize value if role == "year_reduction_pct2023"
assert r(N) == 1
scalar f18 = r(mean)
display "year_reduction_pct_2023 = " %20.6f f18
* f19 = alert_days_2024; expected 1.0
quietly summarize value if role == "d2024"
scalar f19 = r(N)
display "alert_days_2024 = " %20.6f f19
* f20 = year_reduction_mwh_2024; expected -16893.324968
quietly summarize value if role == "year_reduction_mwh2024"
assert r(N) == 1
scalar f20 = r(mean)
display "year_reduction_mwh_2024 = " %20.6f f20
* f21 = year_reduction_pct_2024; expected -6.054528
quietly summarize value if role == "year_reduction_pct2024"
assert r(N) == 1
scalar f21 = r(mean)
display "year_reduction_pct_2024 = " %20.6f f21
