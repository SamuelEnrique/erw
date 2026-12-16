* Reprint the figures of question q319 of chain 920 from q319.csv (Stata; not run here).
* Do American planes burn more jet fuel in December, the month of holiday flights, than in an ordinary month?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q319.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = avg_2017; expected 1680.9166666666667
quietly summarize value if role == "y2017"
scalar f1 = r(mean)
display "avg_2017 = " %20.6f f1
* f2 = max_2017; expected 1762.0
quietly summarize value if role == "y2017"
scalar f2 = r(max)
display "max_2017 = " %20.6f f2
* f3 = max_m_2017; expected 2017-06
quietly summarize value if role == "y2017"
levelsof label if role == "y2017" & value == r(max), local(f3) clean
display "max_m_2017 = `f3'"
* f4 = dec_2017; expected 1756.0
quietly summarize value if role == "m2017_12"
assert r(N) == 1
scalar f4 = r(mean)
display "dec_2017 = " %20.6f f4
* f5 = jul_2017; expected 1734.0
quietly summarize value if role == "m2017_07"
assert r(N) == 1
scalar f5 = r(mean)
display "jul_2017 = " %20.6f f5
* f6 = dec_vs_avg_2017; expected 4.466808784889187
scalar f6 = (f4/f1-1)*100
display "dec_vs_avg_2017 = " %20.6f f6
* f7 = dec_vs_jul_2017; expected 1.2687427912341454
scalar f7 = (f4/f5-1)*100
display "dec_vs_jul_2017 = " %20.6f f7
* f8 = avg_2018; expected 1706.5
quietly summarize value if role == "y2018"
scalar f8 = r(mean)
display "avg_2018 = " %20.6f f8
* f9 = max_2018; expected 1858.0
quietly summarize value if role == "y2018"
scalar f9 = r(max)
display "max_2018 = " %20.6f f9
* f10 = max_m_2018; expected 2018-08
quietly summarize value if role == "y2018"
levelsof label if role == "y2018" & value == r(max), local(f10) clean
display "max_m_2018 = `f10'"
* f11 = dec_2018; expected 1676.0
quietly summarize value if role == "m2018_12"
assert r(N) == 1
scalar f11 = r(mean)
display "dec_2018 = " %20.6f f11
* f12 = jul_2018; expected 1773.0
quietly summarize value if role == "m2018_07"
assert r(N) == 1
scalar f12 = r(mean)
display "jul_2018 = " %20.6f f12
* f13 = dec_vs_avg_2018; expected -1.7872839144447705
scalar f13 = (f11/f8-1)*100
display "dec_vs_avg_2018 = " %20.6f f13
* f14 = dec_vs_jul_2018; expected -5.470953186689231
scalar f14 = (f11/f12-1)*100
display "dec_vs_jul_2018 = " %20.6f f14
* f15 = avg_2019; expected 1742.25
quietly summarize value if role == "y2019"
scalar f15 = r(mean)
display "avg_2019 = " %20.6f f15
* f16 = max_2019; expected 1847.0
quietly summarize value if role == "y2019"
scalar f16 = r(max)
display "max_2019 = " %20.6f f16
* f17 = max_m_2019; expected 2019-07
quietly summarize value if role == "y2019"
levelsof label if role == "y2019" & value == r(max), local(f17) clean
display "max_m_2019 = `f17'"
* f18 = dec_2019; expected 1809.0
quietly summarize value if role == "m2019_12"
assert r(N) == 1
scalar f18 = r(mean)
display "dec_2019 = " %20.6f f18
* f19 = jul_2019; expected 1847.0
quietly summarize value if role == "m2019_07"
assert r(N) == 1
scalar f19 = r(mean)
display "jul_2019 = " %20.6f f19
* f20 = dec_vs_avg_2019; expected 3.831252690486431
scalar f20 = (f18/f15-1)*100
display "dec_vs_avg_2019 = " %20.6f f20
* f21 = dec_vs_jul_2019; expected -2.057390362750411
scalar f21 = (f18/f19-1)*100
display "dec_vs_jul_2019 = " %20.6f f21
* f22 = avg_2020; expected 1077.3333333333333
quietly summarize value if role == "y2020"
scalar f22 = r(mean)
display "avg_2020 = " %20.6f f22
* f23 = max_2020; expected 1673.0
quietly summarize value if role == "y2020"
scalar f23 = r(max)
display "max_2020 = " %20.6f f23
* f24 = max_m_2020; expected 2020-01
quietly summarize value if role == "y2020"
levelsof label if role == "y2020" & value == r(max), local(f24) clean
display "max_m_2020 = `f24'"
* f25 = dec_2020; expected 1148.0
quietly summarize value if role == "m2020_12"
assert r(N) == 1
scalar f25 = r(mean)
display "dec_2020 = " %20.6f f25
* f26 = jul_2020; expected 968.0
quietly summarize value if role == "m2020_07"
assert r(N) == 1
scalar f26 = r(mean)
display "jul_2020 = " %20.6f f26
* f27 = dec_vs_avg_2020; expected 6.559405940594076
scalar f27 = (f25/f22-1)*100
display "dec_vs_avg_2020 = " %20.6f f27
* f28 = dec_vs_jul_2020; expected 18.595041322314042
scalar f28 = (f25/f26-1)*100
display "dec_vs_jul_2020 = " %20.6f f28
* f29 = avg_2021; expected 1368.1666666666667
quietly summarize value if role == "y2021"
scalar f29 = r(mean)
display "avg_2021 = " %20.6f f29
* f30 = max_2021; expected 1563.0
quietly summarize value if role == "y2021"
scalar f30 = r(max)
display "max_2021 = " %20.6f f30
* f31 = max_m_2021; expected 2021-08
quietly summarize value if role == "y2021"
levelsof label if role == "y2021" & value == r(max), local(f31) clean
display "max_m_2021 = `f31'"
* f32 = dec_2021; expected 1517.0
quietly summarize value if role == "m2021_12"
assert r(N) == 1
scalar f32 = r(mean)
display "dec_2021 = " %20.6f f32
* f33 = jul_2021; expected 1501.0
quietly summarize value if role == "m2021_07"
assert r(N) == 1
scalar f33 = r(mean)
display "jul_2021 = " %20.6f f33
* f34 = dec_vs_avg_2021; expected 10.878304300158348
scalar f34 = (f32/f29-1)*100
display "dec_vs_avg_2021 = " %20.6f f34
* f35 = dec_vs_jul_2021; expected 1.065956029313786
scalar f35 = (f32/f33-1)*100
display "dec_vs_jul_2021 = " %20.6f f35
* f36 = avg_2022; expected 1558.8333333333333
quietly summarize value if role == "y2022"
scalar f36 = r(mean)
display "avg_2022 = " %20.6f f36
* f37 = max_2022; expected 1686.0
quietly summarize value if role == "y2022"
scalar f37 = r(max)
display "max_2022 = " %20.6f f37
* f38 = max_m_2022; expected 2022-06
quietly summarize value if role == "y2022"
levelsof label if role == "y2022" & value == r(max), local(f38) clean
display "max_m_2022 = `f38'"
* f39 = dec_2022; expected 1593.0
quietly summarize value if role == "m2022_12"
assert r(N) == 1
scalar f39 = r(mean)
display "dec_2022 = " %20.6f f39
* f40 = jul_2022; expected 1603.0
quietly summarize value if role == "m2022_07"
assert r(N) == 1
scalar f40 = r(mean)
display "jul_2022 = " %20.6f f40
* f41 = dec_vs_avg_2022; expected 2.191810114401793
scalar f41 = (f39/f36-1)*100
display "dec_vs_avg_2022 = " %20.6f f41
* f42 = dec_vs_jul_2022; expected -0.6238303181534621
scalar f42 = (f39/f40-1)*100
display "dec_vs_jul_2022 = " %20.6f f42
* f43 = avg_2023; expected 1652.3333333333333
quietly summarize value if role == "y2023"
scalar f43 = r(mean)
display "avg_2023 = " %20.6f f43
* f44 = max_2023; expected 1755.0
quietly summarize value if role == "y2023"
scalar f44 = r(max)
display "max_2023 = " %20.6f f44
* f45 = max_m_2023; expected 2023-06
quietly summarize value if role == "y2023"
levelsof label if role == "y2023" & value == r(max), local(f45) clean
display "max_m_2023 = `f45'"
* f46 = dec_2023; expected 1668.0
quietly summarize value if role == "m2023_12"
assert r(N) == 1
scalar f46 = r(mean)
display "dec_2023 = " %20.6f f46
* f47 = jul_2023; expected 1753.0
quietly summarize value if role == "m2023_07"
assert r(N) == 1
scalar f47 = r(mean)
display "jul_2023 = " %20.6f f47
* f48 = dec_vs_avg_2023; expected 0.9481541254791281
scalar f48 = (f46/f43-1)*100
display "dec_vs_avg_2023 = " %20.6f f48
* f49 = dec_vs_jul_2023; expected -4.84883057615516
scalar f49 = (f46/f47-1)*100
display "dec_vs_jul_2023 = " %20.6f f49
* f50 = avg_2024; expected 1689.5
quietly summarize value if role == "y2024"
scalar f50 = r(mean)
display "avg_2024 = " %20.6f f50
* f51 = max_2024; expected 1802.0
quietly summarize value if role == "y2024"
scalar f51 = r(max)
display "max_2024 = " %20.6f f51
* f52 = max_m_2024; expected 2024-07
quietly summarize value if role == "y2024"
levelsof label if role == "y2024" & value == r(max), local(f52) clean
display "max_m_2024 = `f52'"
* f53 = dec_2024; expected 1704.0
quietly summarize value if role == "m2024_12"
assert r(N) == 1
scalar f53 = r(mean)
display "dec_2024 = " %20.6f f53
* f54 = jul_2024; expected 1802.0
quietly summarize value if role == "m2024_07"
assert r(N) == 1
scalar f54 = r(mean)
display "jul_2024 = " %20.6f f54
* f55 = dec_vs_avg_2024; expected 0.8582420834566395
scalar f55 = (f53/f50-1)*100
display "dec_vs_avg_2024 = " %20.6f f55
* f56 = dec_vs_jul_2024; expected -5.438401775804658
scalar f56 = (f53/f54-1)*100
display "dec_vs_jul_2024 = " %20.6f f56
* f57 = avg_2025; expected 1736.1666666666667
quietly summarize value if role == "y2025"
scalar f57 = r(mean)
display "avg_2025 = " %20.6f f57
* f58 = max_2025; expected 1867.0
quietly summarize value if role == "y2025"
scalar f58 = r(max)
display "max_2025 = " %20.6f f58
* f59 = max_m_2025; expected 2025-07
quietly summarize value if role == "y2025"
levelsof label if role == "y2025" & value == r(max), local(f59) clean
display "max_m_2025 = `f59'"
* f60 = dec_2025; expected 1729.0
quietly summarize value if role == "m2025_12"
assert r(N) == 1
scalar f60 = r(mean)
display "dec_2025 = " %20.6f f60
* f61 = jul_2025; expected 1867.0
quietly summarize value if role == "m2025_07"
assert r(N) == 1
scalar f61 = r(mean)
display "jul_2025 = " %20.6f f61
* f62 = dec_vs_avg_2025; expected -0.41278679082269454
scalar f62 = (f60/f57-1)*100
display "dec_vs_avg_2025 = " %20.6f f62
* f63 = dec_vs_jul_2025; expected -7.391537225495448
scalar f63 = (f60/f61-1)*100
display "dec_vs_jul_2025 = " %20.6f f63
