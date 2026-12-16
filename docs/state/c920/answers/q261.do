* Reprint the figures of question q261 of chain 920 from q261.csv (Stata; not run here).
* Is the week between Christmas and New Year the quietest week of the year on the grid?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q261.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = year_2019; expected 11004934.268493151
quietly summarize value if role == "all2019"
scalar f1 = r(mean)
display "year_2019 = " %20.6f f1
* f2 = xmas_week_2019; expected 9882467.857142856
quietly summarize value if role == "xw2019"
scalar f2 = r(mean)
display "xmas_week_2019 = " %20.6f f2
* f3 = quiet_week_2019; expected 9315106.42857143
quietly summarize value if role == "qw2019"
scalar f3 = r(mean)
display "quiet_week_2019 = " %20.6f f3
* f4 = xmas_vs_year_2019; expected -10.199664840924017
scalar f4 = (f2/f1-1)*100
display "xmas_vs_year_2019 = " %20.6f f4
* f5 = xmas_vs_quiet_2019; expected 6.090767002202013
scalar f5 = (f2/f3-1)*100
display "xmas_vs_quiet_2019 = " %20.6f f5
* f6 = year_2020; expected 10643290.56830601
quietly summarize value if role == "all2020"
scalar f6 = r(mean)
display "year_2020 = " %20.6f f6
* f7 = xmas_week_2020; expected 10736253.714285715
quietly summarize value if role == "xw2020"
scalar f7 = r(mean)
display "xmas_week_2020 = " %20.6f f7
* f8 = quiet_week_2020; expected 8957828.142857144
quietly summarize value if role == "qw2020"
scalar f8 = r(mean)
display "quiet_week_2020 = " %20.6f f8
* f9 = xmas_vs_year_2020; expected 0.8734436533804013
scalar f9 = (f7/f6-1)*100
display "xmas_vs_year_2020 = " %20.6f f9
* f10 = xmas_vs_quiet_2020; expected 19.85331202013141
scalar f10 = (f7/f8-1)*100
display "xmas_vs_quiet_2020 = " %20.6f f10
* f11 = year_2021; expected 10989988.416438356
quietly summarize value if role == "all2021"
scalar f11 = r(mean)
display "year_2021 = " %20.6f f11
* f12 = xmas_week_2021; expected 10081083.714285715
quietly summarize value if role == "xw2021"
scalar f12 = r(mean)
display "xmas_week_2021 = " %20.6f f12
* f13 = quiet_week_2021; expected 9413604.285714285
quietly summarize value if role == "qw2021"
scalar f13 = r(mean)
display "quiet_week_2021 = " %20.6f f13
* f14 = xmas_vs_year_2021; expected -8.27029718059703
scalar f14 = (f12/f11-1)*100
display "xmas_vs_year_2021 = " %20.6f f14
* f15 = xmas_vs_quiet_2021; expected 7.090583036131748
scalar f15 = (f12/f13-1)*100
display "xmas_vs_quiet_2021 = " %20.6f f15
* f16 = year_2022; expected 11347937.54520548
quietly summarize value if role == "all2022"
scalar f16 = r(mean)
display "year_2022 = " %20.6f f16
* f17 = xmas_week_2022; expected 11400818.142857144
quietly summarize value if role == "xw2022"
scalar f17 = r(mean)
display "xmas_week_2022 = " %20.6f f17
* f18 = quiet_week_2022; expected 9671155.42857143
quietly summarize value if role == "qw2022"
scalar f18 = r(mean)
display "quiet_week_2022 = " %20.6f f18
* f19 = xmas_vs_year_2022; expected 0.4659930268474666
scalar f19 = (f17/f16-1)*100
display "xmas_vs_year_2022 = " %20.6f f19
* f20 = xmas_vs_quiet_2022; expected 17.88475769064557
scalar f20 = (f17/f18-1)*100
display "xmas_vs_quiet_2022 = " %20.6f f20
* f21 = year_2023; expected 11174236.02739726
quietly summarize value if role == "all2023"
scalar f21 = r(mean)
display "year_2023 = " %20.6f f21
* f22 = xmas_week_2023; expected 10570254.0
quietly summarize value if role == "xw2023"
scalar f22 = r(mean)
display "xmas_week_2023 = " %20.6f f22
* f23 = quiet_week_2023; expected 9681068.42857143
quietly summarize value if role == "qw2023"
scalar f23 = r(mean)
display "quiet_week_2023 = " %20.6f f23
* f24 = xmas_vs_year_2023; expected -5.405130390269209
scalar f24 = (f22/f21-1)*100
display "xmas_vs_year_2023 = " %20.6f f24
* f25 = xmas_vs_quiet_2023; expected 9.184787588158617
scalar f25 = (f22/f23-1)*100
display "xmas_vs_quiet_2023 = " %20.6f f25
* f26 = year_2024; expected 11464529.959016394
quietly summarize value if role == "all2024"
scalar f26 = r(mean)
display "year_2024 = " %20.6f f26
* f27 = xmas_week_2024; expected 10509480.0
quietly summarize value if role == "xw2024"
scalar f27 = r(mean)
display "xmas_week_2024 = " %20.6f f27
* f28 = quiet_week_2024; expected 9716739.857142856
quietly summarize value if role == "qw2024"
scalar f28 = r(mean)
display "quiet_week_2024 = " %20.6f f28
* f29 = xmas_vs_year_2024; expected -8.330476368682572
scalar f29 = (f27/f26-1)*100
display "xmas_vs_year_2024 = " %20.6f f29
* f30 = xmas_vs_quiet_2024; expected 8.158499193269986
scalar f30 = (f27/f28-1)*100
display "xmas_vs_quiet_2024 = " %20.6f f30
* f31 = year_2025; expected 11776186.320547946
quietly summarize value if role == "all2025"
scalar f31 = r(mean)
display "year_2025 = " %20.6f f31
* f32 = xmas_week_2025; expected 11235290.0
quietly summarize value if role == "xw2025"
scalar f32 = r(mean)
display "xmas_week_2025 = " %20.6f f32
* f33 = quiet_week_2025; expected 10166276.142857144
quietly summarize value if role == "qw2025"
scalar f33 = r(mean)
display "quiet_week_2025 = " %20.6f f33
* f34 = xmas_vs_year_2025; expected -4.593136570913037
scalar f34 = (f32/f31-1)*100
display "xmas_vs_year_2025 = " %20.6f f34
* f35 = xmas_vs_quiet_2025; expected 10.515294313483192
scalar f35 = (f32/f33-1)*100
display "xmas_vs_quiet_2025 = " %20.6f f35
