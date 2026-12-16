* Reprint the figures of question q343 of chain 920 from q343.csv (Stata; not run here).
* How many earthquakes shook the oil fields of Texas and Oklahoma in 2025, against 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q343.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ok_2010; expected 141.0
quietly summarize value if role == "ok2010"
scalar f1 = r(N)
display "ok_2010 = " %20.6f f1
* f2 = ok_2011; expected 149.0
quietly summarize value if role == "ok2011"
scalar f2 = r(N)
display "ok_2011 = " %20.6f f2
* f3 = ok_2012; expected 80.0
quietly summarize value if role == "ok2012"
scalar f3 = r(N)
display "ok_2012 = " %20.6f f3
* f4 = ok_2013; expected 254.0
quietly summarize value if role == "ok2013"
scalar f4 = r(N)
display "ok_2013 = " %20.6f f4
* f5 = ok_2014; expected 1883.0
quietly summarize value if role == "ok2014"
scalar f5 = r(N)
display "ok_2014 = " %20.6f f5
* f6 = ok_2015; expected 2764.0
quietly summarize value if role == "ok2015"
scalar f6 = r(N)
display "ok_2015 = " %20.6f f6
* f7 = ok_2016; expected 2003.0
quietly summarize value if role == "ok2016"
scalar f7 = r(N)
display "ok_2016 = " %20.6f f7
* f8 = ok_2017; expected 924.0
quietly summarize value if role == "ok2017"
scalar f8 = r(N)
display "ok_2017 = " %20.6f f8
* f9 = ok_2018; expected 572.0
quietly summarize value if role == "ok2018"
scalar f9 = r(N)
display "ok_2018 = " %20.6f f9
* f10 = ok_2019; expected 217.0
quietly summarize value if role == "ok2019"
scalar f10 = r(N)
display "ok_2019 = " %20.6f f10
* f11 = ok_2020; expected 126.0
quietly summarize value if role == "ok2020"
scalar f11 = r(N)
display "ok_2020 = " %20.6f f11
* f12 = ok_2021; expected 117.0
quietly summarize value if role == "ok2021"
scalar f12 = r(N)
display "ok_2021 = " %20.6f f12
* f13 = ok_2022; expected 75.0
quietly summarize value if role == "ok2022"
scalar f13 = r(N)
display "ok_2022 = " %20.6f f13
* f14 = ok_2023; expected 53.0
quietly summarize value if role == "ok2023"
scalar f14 = r(N)
display "ok_2023 = " %20.6f f14
* f15 = ok_2024; expected 65.0
quietly summarize value if role == "ok2024"
scalar f15 = r(N)
display "ok_2024 = " %20.6f f15
* f16 = ok_2025; expected 28.0
quietly summarize value if role == "ok2025"
scalar f16 = r(N)
display "ok_2025 = " %20.6f f16
* f17 = ok_ytd_2025; expected 24.0
quietly summarize value if role == "okytd2025"
scalar f17 = r(N)
display "ok_ytd_2025 = " %20.6f f17
* f18 = ok_ytd_2026; expected 37.0
quietly summarize value if role == "okytd2026"
scalar f18 = r(N)
display "ok_ytd_2026 = " %20.6f f18
* f19 = te_2010; expected 17.0
quietly summarize value if role == "te2010"
scalar f19 = r(N)
display "te_2010 = " %20.6f f19
* f20 = te_2011; expected 41.0
quietly summarize value if role == "te2011"
scalar f20 = r(N)
display "te_2011 = " %20.6f f20
* f21 = te_2012; expected 28.0
quietly summarize value if role == "te2012"
scalar f21 = r(N)
display "te_2012 = " %20.6f f21
* f22 = te_2013; expected 49.0
quietly summarize value if role == "te2013"
scalar f22 = r(N)
display "te_2013 = " %20.6f f22
* f23 = te_2014; expected 37.0
quietly summarize value if role == "te2014"
scalar f23 = r(N)
display "te_2014 = " %20.6f f23
* f24 = te_2015; expected 61.0
quietly summarize value if role == "te2015"
scalar f24 = r(N)
display "te_2015 = " %20.6f f24
* f25 = te_2016; expected 16.0
quietly summarize value if role == "te2016"
scalar f25 = r(N)
display "te_2016 = " %20.6f f25
* f26 = te_2017; expected 57.0
quietly summarize value if role == "te2017"
scalar f26 = r(N)
display "te_2017 = " %20.6f f26
* f27 = te_2018; expected 103.0
quietly summarize value if role == "te2018"
scalar f27 = r(N)
display "te_2018 = " %20.6f f27
* f28 = te_2019; expected 120.0
quietly summarize value if role == "te2019"
scalar f28 = r(N)
display "te_2019 = " %20.6f f28
* f29 = te_2020; expected 166.0
quietly summarize value if role == "te2020"
scalar f29 = r(N)
display "te_2020 = " %20.6f f29
* f30 = te_2021; expected 327.0
quietly summarize value if role == "te2021"
scalar f30 = r(N)
display "te_2021 = " %20.6f f30
* f31 = te_2022; expected 456.0
quietly summarize value if role == "te2022"
scalar f31 = r(N)
display "te_2022 = " %20.6f f31
* f32 = te_2023; expected 443.0
quietly summarize value if role == "te2023"
scalar f32 = r(N)
display "te_2023 = " %20.6f f32
* f33 = te_2024; expected 414.0
quietly summarize value if role == "te2024"
scalar f33 = r(N)
display "te_2024 = " %20.6f f33
* f34 = te_2025; expected 255.0
quietly summarize value if role == "te2025"
scalar f34 = r(N)
display "te_2025 = " %20.6f f34
* f35 = te_ytd_2025; expected 206.0
quietly summarize value if role == "teytd2025"
scalar f35 = r(N)
display "te_ytd_2025 = " %20.6f f35
* f36 = te_ytd_2026; expected 232.0
quietly summarize value if role == "teytd2026"
scalar f36 = r(N)
display "te_ytd_2026 = " %20.6f f36
* f37 = nm_2010; expected 7.0
quietly summarize value if role == "nm2010"
scalar f37 = r(N)
display "nm_2010 = " %20.6f f37
* f38 = nm_2011; expected 10.0
quietly summarize value if role == "nm2011"
scalar f38 = r(N)
display "nm_2011 = " %20.6f f38
* f39 = nm_2012; expected 5.0
quietly summarize value if role == "nm2012"
scalar f39 = r(N)
display "nm_2012 = " %20.6f f39
* f40 = nm_2013; expected 7.0
quietly summarize value if role == "nm2013"
scalar f40 = r(N)
display "nm_2013 = " %20.6f f40
* f41 = nm_2014; expected 5.0
quietly summarize value if role == "nm2014"
scalar f41 = r(N)
display "nm_2014 = " %20.6f f41
* f42 = nm_2015; expected 12.0
quietly summarize value if role == "nm2015"
scalar f42 = r(N)
display "nm_2015 = " %20.6f f42
* f43 = nm_2016; expected 3.0
quietly summarize value if role == "nm2016"
scalar f43 = r(N)
display "nm_2016 = " %20.6f f43
* f44 = nm_2017; expected 9.0
quietly summarize value if role == "nm2017"
scalar f44 = r(N)
display "nm_2017 = " %20.6f f44
* f45 = nm_2018; expected 19.0
quietly summarize value if role == "nm2018"
scalar f45 = r(N)
display "nm_2018 = " %20.6f f45
* f46 = nm_2019; expected 45.0
quietly summarize value if role == "nm2019"
scalar f46 = r(N)
display "nm_2019 = " %20.6f f46
* f47 = nm_2020; expected 141.0
quietly summarize value if role == "nm2020"
scalar f47 = r(N)
display "nm_2020 = " %20.6f f47
* f48 = nm_2021; expected 355.0
quietly summarize value if role == "nm2021"
scalar f48 = r(N)
display "nm_2021 = " %20.6f f48
* f49 = nm_2022; expected 392.0
quietly summarize value if role == "nm2022"
scalar f49 = r(N)
display "nm_2022 = " %20.6f f49
* f50 = nm_2023; expected 322.0
quietly summarize value if role == "nm2023"
scalar f50 = r(N)
display "nm_2023 = " %20.6f f50
* f51 = nm_2024; expected 253.0
quietly summarize value if role == "nm2024"
scalar f51 = r(N)
display "nm_2024 = " %20.6f f51
* f52 = nm_2025; expected 301.0
quietly summarize value if role == "nm2025"
scalar f52 = r(N)
display "nm_2025 = " %20.6f f52
* f53 = nm_ytd_2025; expected 248.0
quietly summarize value if role == "nmytd2025"
scalar f53 = r(N)
display "nm_ytd_2025 = " %20.6f f53
* f54 = nm_ytd_2026; expected 281.0
quietly summarize value if role == "nmytd2026"
scalar f54 = r(N)
display "nm_ytd_2026 = " %20.6f f54
