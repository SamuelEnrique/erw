* Reprint the figures of question q430 of chain 920 from q430.csv (Stata; not run here).
* What does it cost to build a wind farm now, for each kilowatt, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q430.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = capex_2012; expected 2688.8384300786893
quietly summarize value if role == "capex2012"
assert r(N) == 1
scalar f1 = r(mean)
display "capex_2012 = " %20.6f f1
* f2 = lcoe_2012; expected 91.36182000682834
quietly summarize value if role == "lcoe2012"
assert r(N) == 1
scalar f2 = r(mean)
display "lcoe_2012 = " %20.6f f2
* f3 = capex_2013; expected 2637.9123930849487
quietly summarize value if role == "capex2013"
assert r(N) == 1
scalar f3 = r(mean)
display "capex_2013 = " %20.6f f3
* f4 = lcoe_2013; expected 74.43519705838126
quietly summarize value if role == "lcoe2013"
assert r(N) == 1
scalar f4 = r(mean)
display "lcoe_2013 = " %20.6f f4
* f5 = capex_2014; expected 2313.575650458822
quietly summarize value if role == "capex2014"
assert r(N) == 1
scalar f5 = r(mean)
display "capex_2014 = " %20.6f f5
* f6 = lcoe_2014; expected 61.57898887665392
quietly summarize value if role == "lcoe2014"
assert r(N) == 1
scalar f6 = r(mean)
display "lcoe_2014 = " %20.6f f6
* f7 = capex_2015; expected 2132.9801729098745
quietly summarize value if role == "capex2015"
assert r(N) == 1
scalar f7 = r(mean)
display "capex_2015 = " %20.6f f7
* f8 = lcoe_2015; expected 57.00550088761535
quietly summarize value if role == "lcoe2015"
assert r(N) == 1
scalar f8 = r(mean)
display "lcoe_2015 = " %20.6f f8
* f9 = capex_2016; expected 2163.6369890316723
quietly summarize value if role == "capex2016"
assert r(N) == 1
scalar f9 = r(mean)
display "capex_2016 = " %20.6f f9
* f10 = lcoe_2016; expected 50.78476398787975
quietly summarize value if role == "lcoe2016"
assert r(N) == 1
scalar f10 = r(mean)
display "lcoe_2016 = " %20.6f f10
* f11 = capex_2017; expected 2064.477179755346
quietly summarize value if role == "capex2017"
assert r(N) == 1
scalar f11 = r(mean)
display "capex_2017 = " %20.6f f11
* f12 = lcoe_2017; expected 47.7113979608697
quietly summarize value if role == "lcoe2017"
assert r(N) == 1
scalar f12 = r(mean)
display "lcoe_2017 = " %20.6f f12
* f13 = capex_2018; expected 1817.405787152282
quietly summarize value if role == "capex2018"
assert r(N) == 1
scalar f13 = r(mean)
display "capex_2018 = " %20.6f f13
* f14 = lcoe_2018; expected 42.02447137044419
quietly summarize value if role == "lcoe2018"
assert r(N) == 1
scalar f14 = r(mean)
display "lcoe_2018 = " %20.6f f14
* f15 = capex_2019; expected 1766.1468166399966
quietly summarize value if role == "capex2019"
assert r(N) == 1
scalar f15 = r(mean)
display "capex_2019 = " %20.6f f15
* f16 = lcoe_2019; expected 43.31181953746955
quietly summarize value if role == "lcoe2019"
assert r(N) == 1
scalar f16 = r(mean)
display "lcoe_2019 = " %20.6f f16
* f17 = capex_2020; expected 1801.7885968082696
quietly summarize value if role == "capex2020"
assert r(N) == 1
scalar f17 = r(mean)
display "capex_2020 = " %20.6f f17
* f18 = lcoe_2020; expected 44.12552479642236
quietly summarize value if role == "lcoe2020"
assert r(N) == 1
scalar f18 = r(mean)
display "lcoe_2020 = " %20.6f f18
* f19 = capex_2021; expected 1774.4060423704711
quietly summarize value if role == "capex2021"
assert r(N) == 1
scalar f19 = r(mean)
display "capex_2021 = " %20.6f f19
* f20 = lcoe_2021; expected 44.13794642895609
quietly summarize value if role == "lcoe2021"
assert r(N) == 1
scalar f20 = r(mean)
display "lcoe_2021 = " %20.6f f20
* f21 = capex_2022; expected 1583.137997592088
quietly summarize value if role == "capex2022"
assert r(N) == 1
scalar f21 = r(mean)
display "capex_2022 = " %20.6f f21
* f22 = lcoe_2022; expected 39.83157083728906
quietly summarize value if role == "lcoe2022"
assert r(N) == 1
scalar f22 = r(mean)
display "lcoe_2022 = " %20.6f f22
* f23 = capex_2023; expected 1858.2986265366767
quietly summarize value if role == "capex2023"
assert r(N) == 1
scalar f23 = r(mean)
display "capex_2023 = " %20.6f f23
* f24 = lcoe_2023; expected 47.913357749447385
quietly summarize value if role == "lcoe2023"
assert r(N) == 1
scalar f24 = r(mean)
display "lcoe_2023 = " %20.6f f24
* f25 = capex_2024; expected 1890.5012224135
quietly summarize value if role == "capex2024"
assert r(N) == 1
scalar f25 = r(mean)
display "capex_2024 = " %20.6f f25
* f26 = lcoe_2024; expected 49.38311273828172
quietly summarize value if role == "lcoe2024"
assert r(N) == 1
scalar f26 = r(mean)
display "lcoe_2024 = " %20.6f f26
* f27 = capex_2025; expected 2096.227202810496
quietly summarize value if role == "capex2025"
assert r(N) == 1
scalar f27 = r(mean)
display "capex_2025 = " %20.6f f27
* f28 = lcoe_2025; expected 52.08801267790668
quietly summarize value if role == "lcoe2025"
assert r(N) == 1
scalar f28 = r(mean)
display "lcoe_2025 = " %20.6f f28
* f29 = capex_min; expected 1583.137997592088
quietly summarize value if role == "capall"
scalar f29 = r(min)
display "capex_min = " %20.6f f29
* f30 = capex_change_10y; expected -1.7230807189941744
scalar f30 = (f27/f7-1)*100
display "capex_change_10y = " %20.6f f30
* f31 = capex_change_from_2022; expected 32.40963238825696
scalar f31 = (f27/f21-1)*100
display "capex_change_from_2022 = " %20.6f f31
* f32 = lcoe_change_10y; expected -8.626339797282634
scalar f32 = (f28/f8-1)*100
display "lcoe_change_10y = " %20.6f f32
