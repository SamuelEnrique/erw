* Reprint the figures of question q214 of chain 920 from q214.csv (Stata; not run here).
* Do the old "water batteries" (pumped storage) still hold more power than the new grid batteries?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q214.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ph_mw; expected 21931.2
quietly summarize value if role == "ph"
scalar f1 = r(sum)
display "ph_mw = " %20.6f f1
* f2 = ph_n; expected 145.0
quietly summarize value if role == "ph"
scalar f2 = r(N)
display "ph_n = " %20.6f f2
* f3 = bt_mw; expected 56264.2
quietly summarize value if role == "bt"
scalar f3 = r(sum)
display "bt_mw = " %20.6f f3
* f4 = bt_n; expected 1146.0
quietly summarize value if role == "bt"
scalar f4 = r(N)
display "bt_n = " %20.6f f4
* f5 = bt15_mw; expected 56136.4
quietly summarize value if role == "bt15"
scalar f5 = r(sum)
display "bt15_mw = " %20.6f f5
* f6 = bt_over_ph; expected 2.5654866126796527
scalar f6 = f3/f1
display "bt_over_ph = " %20.6f f6
* f7 = bt_mwh; expected 155104.1
quietly summarize value if role == "bt_mwh"
scalar f7 = r(sum)
display "bt_mwh = " %20.6f f7
* f8 = bt_mwh_n; expected 1144.0
quietly summarize value if role == "bt_mwh"
scalar f8 = r(N)
display "bt_mwh_n = " %20.6f f8
* f9 = bt_hours; expected 2.756710306020525
scalar f9 = f7/f3
display "bt_hours = " %20.6f f9
* f10 = bt_mw_2003; expected 40.0
quietly summarize value if role == "bt2003"
scalar f10 = r(sum)
display "bt_mw_2003 = " %20.6f f10
* f11 = bt_mw_2011; expected 0.8
quietly summarize value if role == "bt2011"
scalar f11 = r(sum)
display "bt_mw_2011 = " %20.6f f11
* f12 = bt_mw_2012; expected 60.5
quietly summarize value if role == "bt2012"
scalar f12 = r(sum)
display "bt_mw_2012 = " %20.6f f12
* f13 = bt_mw_2013; expected 4.5
quietly summarize value if role == "bt2013"
scalar f13 = r(sum)
display "bt_mw_2013 = " %20.6f f13
* f14 = bt_mw_2014; expected 22.0
quietly summarize value if role == "bt2014"
scalar f14 = r(sum)
display "bt_mw_2014 = " %20.6f f14
* f15 = bt_mw_2015; expected 99.9
quietly summarize value if role == "bt2015"
scalar f15 = r(sum)
display "bt_mw_2015 = " %20.6f f15
* f16 = bt_mw_2016; expected 185.2
quietly summarize value if role == "bt2016"
scalar f16 = r(sum)
display "bt_mw_2016 = " %20.6f f16
* f17 = bt_mw_2017; expected 82.6
quietly summarize value if role == "bt2017"
scalar f17 = r(sum)
display "bt_mw_2017 = " %20.6f f17
* f18 = bt_mw_2018; expected 200.4
quietly summarize value if role == "bt2018"
scalar f18 = r(sum)
display "bt_mw_2018 = " %20.6f f18
* f19 = bt_mw_2019; expected 193.1
quietly summarize value if role == "bt2019"
scalar f19 = r(sum)
display "bt_mw_2019 = " %20.6f f19
* f20 = bt_mw_2020; expected 584.0
quietly summarize value if role == "bt2020"
scalar f20 = r(sum)
display "bt_mw_2020 = " %20.6f f20
* f21 = bt_mw_2021; expected 3005.8
quietly summarize value if role == "bt2021"
scalar f21 = r(sum)
display "bt_mw_2021 = " %20.6f f21
* f22 = bt_mw_2022; expected 4126.5
quietly summarize value if role == "bt2022"
scalar f22 = r(sum)
display "bt_mw_2022 = " %20.6f f22
* f23 = bt_mw_2023; expected 7118.5
quietly summarize value if role == "bt2023"
scalar f23 = r(sum)
display "bt_mw_2023 = " %20.6f f23
* f24 = bt_mw_2024; expected 11066.0
quietly summarize value if role == "bt2024"
scalar f24 = r(sum)
display "bt_mw_2024 = " %20.6f f24
* f25 = bt_mw_2025; expected 16375.4
quietly summarize value if role == "bt2025"
scalar f25 = r(sum)
display "bt_mw_2025 = " %20.6f f25
* f26 = bt_mw_2026; expected 13099.0
quietly summarize value if role == "bt2026"
scalar f26 = r(sum)
display "bt_mw_2026 = " %20.6f f26
