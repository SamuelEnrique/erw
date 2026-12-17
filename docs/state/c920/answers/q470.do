* Reprint the figures of question q470 of chain 920 from q470.csv (Stata; not run here).
* How much capacity signed agreements to connect to the grid in the newest year held, against five years before?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q470.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = signed_mw; expected 499251.4652871611
quietly summarize value if role == "signed"
scalar f1 = r(sum)
display "signed_mw = " %20.6f f1
* f2 = signed_n; expected 2522.0
quietly summarize value if role == "signed"
scalar f2 = r(N)
display "signed_n = " %20.6f f2
* f3 = signed_top_mw; expected 142012.41399068738
quietly summarize value if role == "signed_fuel"
scalar f3 = r(max)
display "signed_top_mw = " %20.6f f3
* f4 = signed_top_fuel; expected Solar
quietly summarize value if role == "signed_fuel"
levelsof label if role == "signed_fuel" & value == r(max), local(f4) clean
display "signed_top_fuel = `f4'"
* f5 = mw_2015; expected 28002.36480236511
quietly summarize value if role == "y2015"
scalar f5 = r(sum)
display "mw_2015 = " %20.6f f5
* f6 = n_2015; expected 178.0
quietly summarize value if role == "y2015"
scalar f6 = r(N)
display "n_2015 = " %20.6f f6
* f7 = mw_2016; expected 22913.19600296974
quietly summarize value if role == "y2016"
scalar f7 = r(sum)
display "mw_2016 = " %20.6f f7
* f8 = n_2016; expected 130.0
quietly summarize value if role == "y2016"
scalar f8 = r(N)
display "n_2016 = " %20.6f f8
* f9 = mw_2017; expected 15533.162000231743
quietly summarize value if role == "y2017"
scalar f9 = r(sum)
display "mw_2017 = " %20.6f f9
* f10 = n_2017; expected 115.0
quietly summarize value if role == "y2017"
scalar f10 = r(N)
display "n_2017 = " %20.6f f10
* f11 = mw_2018; expected 31647.090000332
quietly summarize value if role == "y2018"
scalar f11 = r(sum)
display "mw_2018 = " %20.6f f11
* f12 = n_2018; expected 216.0
quietly summarize value if role == "y2018"
scalar f12 = r(N)
display "n_2018 = " %20.6f f12
* f13 = mw_2019; expected 40631.46499780655
quietly summarize value if role == "y2019"
scalar f13 = r(sum)
display "mw_2019 = " %20.6f f13
* f14 = n_2019; expected 270.0
quietly summarize value if role == "y2019"
scalar f14 = r(N)
display "n_2019 = " %20.6f f14
* f15 = mw_2020; expected 45695.867001714825
quietly summarize value if role == "y2020"
scalar f15 = r(sum)
display "mw_2020 = " %20.6f f15
* f16 = n_2020; expected 302.0
quietly summarize value if role == "y2020"
scalar f16 = r(N)
display "n_2020 = " %20.6f f16
* f17 = mw_2021; expected 62163.86499846673
quietly summarize value if role == "y2021"
scalar f17 = r(sum)
display "mw_2021 = " %20.6f f17
* f18 = n_2021; expected 338.0
quietly summarize value if role == "y2021"
scalar f18 = r(N)
display "n_2021 = " %20.6f f18
* f19 = mw_2022; expected 52326.888999523166
quietly summarize value if role == "y2022"
scalar f19 = r(sum)
display "mw_2022 = " %20.6f f19
* f20 = n_2022; expected 265.0
quietly summarize value if role == "y2022"
scalar f20 = r(N)
display "n_2022 = " %20.6f f20
* f21 = mw_2023; expected 74667.16000817204
quietly summarize value if role == "y2023"
scalar f21 = r(sum)
display "mw_2023 = " %20.6f f21
* f22 = n_2023; expected 363.0
quietly summarize value if role == "y2023"
scalar f22 = r(N)
display "n_2023 = " %20.6f f22
* f23 = mw_2024; expected 63089.31667366333
quietly summarize value if role == "y2024"
scalar f23 = r(sum)
display "mw_2024 = " %20.6f f23
* f24 = n_2024; expected 290.0
quietly summarize value if role == "y2024"
scalar f24 = r(N)
display "n_2024 = " %20.6f f24
* f25 = mw_2025; expected 114131.95540454278
quietly summarize value if role == "y2025"
scalar f25 = r(sum)
display "mw_2025 = " %20.6f f25
* f26 = n_2025; expected 426.0
quietly summarize value if role == "y2025"
scalar f26 = r(N)
display "n_2025 = " %20.6f f26
* f27 = mw_2025_on_2020; expected 2.4976428480995834
scalar f27 = f25/f15
display "mw_2025_on_2020 = " %20.6f f27
