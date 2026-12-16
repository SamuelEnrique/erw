* Reprint the figures of question q231 of chain 920 from q231.csv (Stata; not run here).
* How much less gasoline do Americans buy in January than in July?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q231.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = low_2017; expected 2017-01
quietly summarize value if role == "all2017"
levelsof label if role == "all2017" & value == r(min), local(f1) clean
display "low_2017 = `f1'"
* f2 = high_2017; expected 2017-06
quietly summarize value if role == "all2017"
levelsof label if role == "all2017" & value == r(max), local(f2) clean
display "high_2017 = `f2'"
* f3 = min_2017; expected 8507.0
quietly summarize value if role == "all2017"
scalar f3 = r(min)
display "min_2017 = " %20.6f f3
* f4 = max_2017; expected 9772.0
quietly summarize value if role == "all2017"
scalar f4 = r(max)
display "max_2017 = " %20.6f f4
* f5 = low_2018; expected 2018-01
quietly summarize value if role == "all2018"
levelsof label if role == "all2018" & value == r(min), local(f5) clean
display "low_2018 = `f5'"
* f6 = high_2018; expected 2018-06
quietly summarize value if role == "all2018"
levelsof label if role == "all2018" & value == r(max), local(f6) clean
display "high_2018 = `f6'"
* f7 = min_2018; expected 8788.0
quietly summarize value if role == "all2018"
scalar f7 = r(min)
display "min_2018 = " %20.6f f7
* f8 = max_2018; expected 9797.0
quietly summarize value if role == "all2018"
scalar f8 = r(max)
display "max_2018 = " %20.6f f8
* f9 = low_2019; expected 2019-01
quietly summarize value if role == "all2019"
levelsof label if role == "all2019" & value == r(min), local(f9) clean
display "low_2019 = `f9'"
* f10 = high_2019; expected 2019-08
quietly summarize value if role == "all2019"
levelsof label if role == "all2019" & value == r(max), local(f10) clean
display "high_2019 = `f10'"
* f11 = min_2019; expected 8778.0
quietly summarize value if role == "all2019"
scalar f11 = r(min)
display "min_2019 = " %20.6f f11
* f12 = max_2019; expected 9834.0
quietly summarize value if role == "all2019"
scalar f12 = r(max)
display "max_2019 = " %20.6f f12
* f13 = low_2020; expected 2020-04
quietly summarize value if role == "all2020"
levelsof label if role == "all2020" & value == r(min), local(f13) clean
display "low_2020 = `f13'"
* f14 = high_2020; expected 2020-02
quietly summarize value if role == "all2020"
levelsof label if role == "all2020" & value == r(max), local(f14) clean
display "high_2020 = `f14'"
* f15 = min_2020; expected 5866.0
quietly summarize value if role == "all2020"
scalar f15 = r(min)
display "min_2020 = " %20.6f f15
* f16 = max_2020; expected 9050.0
quietly summarize value if role == "all2020"
scalar f16 = r(max)
display "max_2020 = " %20.6f f16
* f17 = low_2021; expected 2021-01
quietly summarize value if role == "all2021"
levelsof label if role == "all2021" & value == r(min), local(f17) clean
display "low_2021 = `f17'"
* f18 = high_2021; expected 2021-06
quietly summarize value if role == "all2021"
levelsof label if role == "all2021" & value == r(max), local(f18) clean
display "high_2021 = `f18'"
* f19 = min_2021; expected 7723.0
quietly summarize value if role == "all2021"
scalar f19 = r(min)
display "min_2021 = " %20.6f f19
* f20 = max_2021; expected 9362.0
quietly summarize value if role == "all2021"
scalar f20 = r(max)
display "max_2021 = " %20.6f f20
* f21 = low_2022; expected 2022-01
quietly summarize value if role == "all2022"
levelsof label if role == "all2022" & value == r(min), local(f21) clean
display "low_2022 = `f21'"
* f22 = high_2022; expected 2022-05
quietly summarize value if role == "all2022"
levelsof label if role == "all2022" & value == r(max), local(f22) clean
display "high_2022 = `f22'"
* f23 = min_2022; expected 8062.0
quietly summarize value if role == "all2022"
scalar f23 = r(min)
display "min_2022 = " %20.6f f23
* f24 = max_2022; expected 9119.0
quietly summarize value if role == "all2022"
scalar f24 = r(max)
display "max_2022 = " %20.6f f24
* f25 = low_2023; expected 2023-01
quietly summarize value if role == "all2023"
levelsof label if role == "all2023" & value == r(min), local(f25) clean
display "low_2023 = `f25'"
* f26 = high_2023; expected 2023-06
quietly summarize value if role == "all2023"
levelsof label if role == "all2023" & value == r(max), local(f26) clean
display "high_2023 = `f26'"
* f27 = min_2023; expected 8291.0
quietly summarize value if role == "all2023"
scalar f27 = r(min)
display "min_2023 = " %20.6f f27
* f28 = max_2023; expected 9366.0
quietly summarize value if role == "all2023"
scalar f28 = r(max)
display "max_2023 = " %20.6f f28
* f29 = low_2024; expected 2024-01
quietly summarize value if role == "all2024"
levelsof label if role == "all2024" & value == r(min), local(f29) clean
display "low_2024 = `f29'"
* f30 = high_2024; expected 2024-05
quietly summarize value if role == "all2024"
levelsof label if role == "all2024" & value == r(max), local(f30) clean
display "high_2024 = `f30'"
* f31 = min_2024; expected 8290.0
quietly summarize value if role == "all2024"
scalar f31 = r(min)
display "min_2024 = " %20.6f f31
* f32 = max_2024; expected 9391.0
quietly summarize value if role == "all2024"
scalar f32 = r(max)
display "max_2024 = " %20.6f f32
* f33 = low_2025; expected 2025-01
quietly summarize value if role == "all2025"
levelsof label if role == "all2025" & value == r(min), local(f33) clean
display "low_2025 = `f33'"
* f34 = high_2025; expected 2025-06
quietly summarize value if role == "all2025"
levelsof label if role == "all2025" & value == r(max), local(f34) clean
display "high_2025 = `f34'"
* f35 = min_2025; expected 8442.0
quietly summarize value if role == "all2025"
scalar f35 = r(min)
display "min_2025 = " %20.6f f35
* f36 = max_2025; expected 9394.0
quietly summarize value if role == "all2025"
scalar f36 = r(max)
display "max_2025 = " %20.6f f36
* f37 = low_2026; expected 2026-01
quietly summarize value if role == "all2026"
levelsof label if role == "all2026" & value == r(min), local(f37) clean
display "low_2026 = `f37'"
* f38 = high_2026; expected 2026-04
quietly summarize value if role == "all2026"
levelsof label if role == "all2026" & value == r(max), local(f38) clean
display "high_2026 = `f38'"
* f39 = min_2026; expected 8258.0
quietly summarize value if role == "all2026"
scalar f39 = r(min)
display "min_2026 = " %20.6f f39
* f40 = max_2026; expected 9123.0
quietly summarize value if role == "all2026"
scalar f40 = r(max)
display "max_2026 = " %20.6f f40
* f41 = jan_2017; expected 8507.0
quietly summarize value if role == "jan2017"
assert r(N) == 1
scalar f41 = r(mean)
display "jan_2017 = " %20.6f f41
* f42 = jul_2017; expected 9595.0
quietly summarize value if role == "jul2017"
assert r(N) == 1
scalar f42 = r(mean)
display "jul_2017 = " %20.6f f42
* f43 = jan_vs_jul_2017; expected -11.3392391870766
scalar f43 = (f41/f42-1)*100
display "jan_vs_jul_2017 = " %20.6f f43
* f44 = jan_2018; expected 8788.0
quietly summarize value if role == "jan2018"
assert r(N) == 1
scalar f44 = r(mean)
display "jan_2018 = " %20.6f f44
* f45 = jul_2018; expected 9640.0
quietly summarize value if role == "jul2018"
assert r(N) == 1
scalar f45 = r(mean)
display "jul_2018 = " %20.6f f45
* f46 = jan_vs_jul_2018; expected -8.838174273858924
scalar f46 = (f44/f45-1)*100
display "jan_vs_jul_2018 = " %20.6f f46
* f47 = jan_2019; expected 8778.0
quietly summarize value if role == "jan2019"
assert r(N) == 1
scalar f47 = r(mean)
display "jan_2019 = " %20.6f f47
* f48 = jul_2019; expected 9533.0
quietly summarize value if role == "jul2019"
assert r(N) == 1
scalar f48 = r(mean)
display "jul_2019 = " %20.6f f48
* f49 = jan_vs_jul_2019; expected -7.919857337669145
scalar f49 = (f47/f48-1)*100
display "jan_vs_jul_2019 = " %20.6f f49
* f50 = jan_2020; expected 8724.0
quietly summarize value if role == "jan2020"
assert r(N) == 1
scalar f50 = r(mean)
display "jan_2020 = " %20.6f f50
* f51 = jul_2020; expected 8460.0
quietly summarize value if role == "jul2020"
assert r(N) == 1
scalar f51 = r(mean)
display "jul_2020 = " %20.6f f51
* f52 = jan_vs_jul_2020; expected 3.1205673758865293
scalar f52 = (f50/f51-1)*100
display "jan_vs_jul_2020 = " %20.6f f52
* f53 = jan_2021; expected 7723.0
quietly summarize value if role == "jan2021"
assert r(N) == 1
scalar f53 = r(mean)
display "jan_2021 = " %20.6f f53
* f54 = jul_2021; expected 9297.0
quietly summarize value if role == "jul2021"
assert r(N) == 1
scalar f54 = r(mean)
display "jul_2021 = " %20.6f f54
* f55 = jan_vs_jul_2021; expected -16.930192535226418
scalar f55 = (f53/f54-1)*100
display "jan_vs_jul_2021 = " %20.6f f55
* f56 = jan_2022; expected 8062.0
quietly summarize value if role == "jan2022"
assert r(N) == 1
scalar f56 = r(mean)
display "jan_2022 = " %20.6f f56
* f57 = jul_2022; expected 8812.0
quietly summarize value if role == "jul2022"
assert r(N) == 1
scalar f57 = r(mean)
display "jul_2022 = " %20.6f f57
* f58 = jan_vs_jul_2022; expected -8.511121198365867
scalar f58 = (f56/f57-1)*100
display "jan_vs_jul_2022 = " %20.6f f58
* f59 = jan_2023; expected 8291.0
quietly summarize value if role == "jan2023"
assert r(N) == 1
scalar f59 = r(mean)
display "jan_2023 = " %20.6f f59
* f60 = jul_2023; expected 8979.0
quietly summarize value if role == "jul2023"
assert r(N) == 1
scalar f60 = r(mean)
display "jul_2023 = " %20.6f f60
* f61 = jan_vs_jul_2023; expected -7.66232319857445
scalar f61 = (f59/f60-1)*100
display "jan_vs_jul_2023 = " %20.6f f61
* f62 = jan_2024; expected 8290.0
quietly summarize value if role == "jan2024"
assert r(N) == 1
scalar f62 = r(mean)
display "jan_2024 = " %20.6f f62
* f63 = jul_2024; expected 9318.0
quietly summarize value if role == "jul2024"
assert r(N) == 1
scalar f63 = r(mean)
display "jul_2024 = " %20.6f f63
* f64 = jan_vs_jul_2024; expected -11.032410388495384
scalar f64 = (f62/f63-1)*100
display "jan_vs_jul_2024 = " %20.6f f64
* f65 = jan_2025; expected 8442.0
quietly summarize value if role == "jan2025"
assert r(N) == 1
scalar f65 = r(mean)
display "jan_2025 = " %20.6f f65
* f66 = jul_2025; expected 9177.0
quietly summarize value if role == "jul2025"
assert r(N) == 1
scalar f66 = r(mean)
display "jul_2025 = " %20.6f f66
* f67 = jan_vs_jul_2025; expected -8.0091533180778
scalar f67 = (f65/f66-1)*100
display "jan_vs_jul_2025 = " %20.6f f67
* f68 = jan_2026; expected 8258.0
quietly summarize value if role == "jan2026"
assert r(N) == 1
scalar f68 = r(mean)
display "jan_2026 = " %20.6f f68
* f69 = jul_2026; expected 8946.0
quietly summarize value if role == "jul2026"
assert r(N) == 1
scalar f69 = r(mean)
display "jul_2026 = " %20.6f f69
* f70 = jan_vs_jul_2026; expected -7.690587972278118
scalar f70 = (f68/f69-1)*100
display "jan_vs_jul_2026 = " %20.6f f70
