* Reprint the figures of question q451 of chain 920 from q451.csv (Stata; not run here).
* How much wind power did the grid of the central plains (the Southwest Power Pool) turn away this year, against last year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q451.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_ytd_2015; expected 275632.84
quietly summarize value if role == "wy2015"
scalar f1 = r(sum)
display "wind_ytd_2015 = " %20.6f f1
* f2 = solar_ytd_2015; expected 0.0
quietly summarize value if role == "sy2015"
scalar f2 = r(sum)
display "solar_ytd_2015 = " %20.6f f2
* f3 = wind_full_2015; expected 295944.071
quietly summarize value if role == "wf2015"
scalar f3 = r(sum)
display "wind_full_2015 = " %20.6f f3
* f4 = wind_ytd_2016; expected 632059.627
quietly summarize value if role == "wy2016"
scalar f4 = r(sum)
display "wind_ytd_2016 = " %20.6f f4
* f5 = solar_ytd_2016; expected 0.0
quietly summarize value if role == "sy2016"
scalar f5 = r(sum)
display "solar_ytd_2016 = " %20.6f f5
* f6 = wind_full_2016; expected 760917.493
quietly summarize value if role == "wf2016"
scalar f6 = r(sum)
display "wind_full_2016 = " %20.6f f6
* f7 = wind_ytd_2017; expected 1677180.954
quietly summarize value if role == "wy2017"
scalar f7 = r(sum)
display "wind_ytd_2017 = " %20.6f f7
* f8 = solar_ytd_2017; expected 0.0
quietly summarize value if role == "sy2017"
scalar f8 = r(sum)
display "solar_ytd_2017 = " %20.6f f8
* f9 = wind_full_2017; expected 1694987.8260000001
quietly summarize value if role == "wf2017"
scalar f9 = r(sum)
display "wind_full_2017 = " %20.6f f9
* f10 = wind_ytd_2018; expected 790064.165
quietly summarize value if role == "wy2018"
scalar f10 = r(sum)
display "wind_ytd_2018 = " %20.6f f10
* f11 = solar_ytd_2018; expected 0.0
quietly summarize value if role == "sy2018"
scalar f11 = r(sum)
display "solar_ytd_2018 = " %20.6f f11
* f12 = wind_full_2018; expected 838554.842
quietly summarize value if role == "wf2018"
scalar f12 = r(sum)
display "wind_full_2018 = " %20.6f f12
* f13 = wind_ytd_2019; expected 1157211.46
quietly summarize value if role == "wy2019"
scalar f13 = r(sum)
display "wind_ytd_2019 = " %20.6f f13
* f14 = solar_ytd_2019; expected 0.0
quietly summarize value if role == "sy2019"
scalar f14 = r(sum)
display "solar_ytd_2019 = " %20.6f f14
* f15 = wind_full_2019; expected 1189171.829
quietly summarize value if role == "wf2019"
scalar f15 = r(sum)
display "wind_full_2019 = " %20.6f f15
* f16 = wind_ytd_2020; expected 1928509.3159999999
quietly summarize value if role == "wy2020"
scalar f16 = r(sum)
display "wind_ytd_2020 = " %20.6f f16
* f17 = solar_ytd_2020; expected 0.0
quietly summarize value if role == "sy2020"
scalar f17 = r(sum)
display "solar_ytd_2020 = " %20.6f f17
* f18 = wind_full_2020; expected 2134390.656
quietly summarize value if role == "wf2020"
scalar f18 = r(sum)
display "wind_full_2020 = " %20.6f f18
* f19 = wind_ytd_2021; expected 5794941.069
quietly summarize value if role == "wy2021"
scalar f19 = r(sum)
display "wind_ytd_2021 = " %20.6f f19
* f20 = solar_ytd_2021; expected 0.0
quietly summarize value if role == "sy2021"
scalar f20 = r(sum)
display "solar_ytd_2021 = " %20.6f f20
* f21 = wind_full_2021; expected 6353740.393
quietly summarize value if role == "wf2021"
scalar f21 = r(sum)
display "wind_full_2021 = " %20.6f f21
* f22 = wind_ytd_2022; expected 10576426.631
quietly summarize value if role == "wy2022"
scalar f22 = r(sum)
display "wind_ytd_2022 = " %20.6f f22
* f23 = solar_ytd_2022; expected 4563.336
quietly summarize value if role == "sy2022"
scalar f23 = r(sum)
display "solar_ytd_2022 = " %20.6f f23
* f24 = wind_full_2022; expected 11235614.119
quietly summarize value if role == "wf2022"
scalar f24 = r(sum)
display "wind_full_2022 = " %20.6f f24
* f25 = wind_ytd_2023; expected 10773475.44
quietly summarize value if role == "wy2023"
scalar f25 = r(sum)
display "wind_ytd_2023 = " %20.6f f25
* f26 = solar_ytd_2023; expected 36126.159999999996
quietly summarize value if role == "sy2023"
scalar f26 = r(sum)
display "solar_ytd_2023 = " %20.6f f26
* f27 = wind_full_2023; expected 11423441.235
quietly summarize value if role == "wf2023"
scalar f27 = r(sum)
display "wind_full_2023 = " %20.6f f27
* f28 = wind_ytd_2024; expected 14923945.906
quietly summarize value if role == "wy2024"
scalar f28 = r(sum)
display "wind_ytd_2024 = " %20.6f f28
* f29 = solar_ytd_2024; expected 82078.739
quietly summarize value if role == "sy2024"
scalar f29 = r(sum)
display "solar_ytd_2024 = " %20.6f f29
* f30 = wind_full_2024; expected 15568332.363
quietly summarize value if role == "wf2024"
scalar f30 = r(sum)
display "wind_full_2024 = " %20.6f f30
* f31 = wind_ytd_2025; expected 12528263.952
quietly summarize value if role == "wy2025"
scalar f31 = r(sum)
display "wind_ytd_2025 = " %20.6f f31
* f32 = solar_ytd_2025; expected 102298.88
quietly summarize value if role == "sy2025"
scalar f32 = r(sum)
display "solar_ytd_2025 = " %20.6f f32
* f33 = wind_full_2025; expected 13389377.705
quietly summarize value if role == "wf2025"
scalar f33 = r(sum)
display "wind_full_2025 = " %20.6f f33
* f34 = wind_ytd_2026; expected 12529643.895
quietly summarize value if role == "wy2026"
scalar f34 = r(sum)
display "wind_ytd_2026 = " %20.6f f34
* f35 = solar_ytd_2026; expected 202327.842
quietly summarize value if role == "sy2026"
scalar f35 = r(sum)
display "solar_ytd_2026 = " %20.6f f35
* f36 = curtailed_wind_economic_mwh_2026; expected 1556613.865
quietly summarize value if role == "curtailed_wind_economic_mwh_2026"
scalar f36 = r(sum)
display "curtailed_wind_economic_mwh_2026 = " %20.6f f36
* f37 = curtailed_wind_manual_mwh_2026; expected 285608.992
quietly summarize value if role == "curtailed_wind_manual_mwh_2026"
scalar f37 = r(sum)
display "curtailed_wind_manual_mwh_2026 = " %20.6f f37
* f38 = curtailed_wind_redispatch_mwh_2026; expected 10687421.028
quietly summarize value if role == "curtailed_wind_redispatch_mwh_2026"
scalar f38 = r(sum)
display "curtailed_wind_redispatch_mwh_2026 = " %20.6f f38
* f39 = swpw_wind_2026; expected 42028.921
quietly summarize value if role == "swpw_wind_2026"
scalar f39 = r(sum)
display "swpw_wind_2026 = " %20.6f f39
* f40 = swpw_solar_2026; expected 212512.51
quietly summarize value if role == "swpw_solar_2026"
scalar f40 = r(sum)
display "swpw_solar_2026 = " %20.6f f40
* f41 = wind_change_ytd; expected 0.01101463862260843
scalar f41 = (f34/f31-1)*100
display "wind_change_ytd = " %20.6f f41
