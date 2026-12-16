* Reprint the figures of question q240 of chain 920 from q240.csv (Stata; not run here).
* In which month of the year are most new solar farms switched on?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q240.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = all3_mw; expected 80703.9
quietly summarize value if role == "y3"
scalar f1 = r(sum)
display "all3_mw = " %20.6f f1
* f2 = m01_mw; expected 7054.1
quietly summarize value if role == "m01"
scalar f2 = r(sum)
display "m01_mw = " %20.6f f2
* f3 = m01_units; expected 138.0
quietly summarize value if role == "m01"
scalar f3 = r(N)
display "m01_units = " %20.6f f3
* f4 = m01_pct; expected 8.74071761092091
scalar f4 = f2/f1*100
display "m01_pct = " %20.6f f4
* f5 = y2023m01_mw; expected 1213.8
quietly summarize value if role == "y2023m01"
scalar f5 = r(sum)
display "y2023m01_mw = " %20.6f f5
* f6 = y2024m01_mw; expected 2555.7
quietly summarize value if role == "y2024m01"
scalar f6 = r(sum)
display "y2024m01_mw = " %20.6f f6
* f7 = y2025m01_mw; expected 3284.6
quietly summarize value if role == "y2025m01"
scalar f7 = r(sum)
display "y2025m01_mw = " %20.6f f7
* f8 = m02_mw; expected 2347.4
quietly summarize value if role == "m02"
scalar f8 = r(sum)
display "m02_mw = " %20.6f f8
* f9 = m02_units; expected 91.0
quietly summarize value if role == "m02"
scalar f9 = r(N)
display "m02_units = " %20.6f f9
* f10 = m02_pct; expected 2.908657450259529
scalar f10 = f8/f1*100
display "m02_pct = " %20.6f f10
* f11 = y2023m02_mw; expected 557.3
quietly summarize value if role == "y2023m02"
scalar f11 = r(sum)
display "y2023m02_mw = " %20.6f f11
* f12 = y2024m02_mw; expected 624.6
quietly summarize value if role == "y2024m02"
scalar f12 = r(sum)
display "y2024m02_mw = " %20.6f f12
* f13 = y2025m02_mw; expected 1165.5
quietly summarize value if role == "y2025m02"
scalar f13 = r(sum)
display "y2025m02_mw = " %20.6f f13
* f14 = m03_mw; expected 6165.5
quietly summarize value if role == "m03"
scalar f14 = r(sum)
display "m03_mw = " %20.6f f14
* f15 = m03_units; expected 148.0
quietly summarize value if role == "m03"
scalar f15 = r(N)
display "m03_units = " %20.6f f15
* f16 = m03_pct; expected 7.639655580461416
scalar f16 = f14/f1*100
display "m03_pct = " %20.6f f16
* f17 = y2023m03_mw; expected 559.2
quietly summarize value if role == "y2023m03"
scalar f17 = r(sum)
display "y2023m03_mw = " %20.6f f17
* f18 = y2024m03_mw; expected 2993.9
quietly summarize value if role == "y2024m03"
scalar f18 = r(sum)
display "y2024m03_mw = " %20.6f f18
* f19 = y2025m03_mw; expected 2612.4
quietly summarize value if role == "y2025m03"
scalar f19 = r(sum)
display "y2025m03_mw = " %20.6f f19
* f20 = m04_mw; expected 4526.2
quietly summarize value if role == "m04"
scalar f20 = r(sum)
display "m04_mw = " %20.6f f20
* f21 = m04_units; expected 122.0
quietly summarize value if role == "m04"
scalar f21 = r(N)
display "m04_units = " %20.6f f21
* f22 = m04_pct; expected 5.608403063544637
scalar f22 = f20/f1*100
display "m04_pct = " %20.6f f22
* f23 = y2023m04_mw; expected 974.5
quietly summarize value if role == "y2023m04"
scalar f23 = r(sum)
display "y2023m04_mw = " %20.6f f23
* f24 = y2024m04_mw; expected 1425.4
quietly summarize value if role == "y2024m04"
scalar f24 = r(sum)
display "y2024m04_mw = " %20.6f f24
* f25 = y2025m04_mw; expected 2126.3
quietly summarize value if role == "y2025m04"
scalar f25 = r(sum)
display "y2025m04_mw = " %20.6f f25
* f26 = m05_mw; expected 5087.7
quietly summarize value if role == "m05"
scalar f26 = r(sum)
display "m05_mw = " %20.6f f26
* f27 = m05_units; expected 133.0
quietly summarize value if role == "m05"
scalar f27 = r(N)
display "m05_units = " %20.6f f27
* f28 = m05_pct; expected 6.304156304713898
scalar f28 = f26/f1*100
display "m05_pct = " %20.6f f28
* f29 = y2023m05_mw; expected 1119.8
quietly summarize value if role == "y2023m05"
scalar f29 = r(sum)
display "y2023m05_mw = " %20.6f f29
* f30 = y2024m05_mw; expected 2576.8
quietly summarize value if role == "y2024m05"
scalar f30 = r(sum)
display "y2024m05_mw = " %20.6f f30
* f31 = y2025m05_mw; expected 1391.1
quietly summarize value if role == "y2025m05"
scalar f31 = r(sum)
display "y2025m05_mw = " %20.6f f31
* f32 = m06_mw; expected 6920.0
quietly summarize value if role == "m06"
scalar f32 = r(sum)
display "m06_mw = " %20.6f f32
* f33 = m06_units; expected 152.0
quietly summarize value if role == "m06"
scalar f33 = r(N)
display "m06_units = " %20.6f f33
* f34 = m06_pct; expected 8.574554637384315
scalar f34 = f32/f1*100
display "m06_pct = " %20.6f f34
* f35 = y2023m06_mw; expected 1636.6
quietly summarize value if role == "y2023m06"
scalar f35 = r(sum)
display "y2023m06_mw = " %20.6f f35
* f36 = y2024m06_mw; expected 2736.0
quietly summarize value if role == "y2024m06"
scalar f36 = r(sum)
display "y2024m06_mw = " %20.6f f36
* f37 = y2025m06_mw; expected 2547.4
quietly summarize value if role == "y2025m06"
scalar f37 = r(sum)
display "y2025m06_mw = " %20.6f f37
* f38 = m07_mw; expected 3922.7
quietly summarize value if role == "m07"
scalar f38 = r(sum)
display "m07_mw = " %20.6f f38
* f39 = m07_units; expected 149.0
quietly summarize value if role == "m07"
scalar f39 = r(N)
display "m07_units = " %20.6f f39
* f40 = m07_pct; expected 4.860607727755412
scalar f40 = f38/f1*100
display "m07_pct = " %20.6f f40
* f41 = y2023m07_mw; expected 1407.4
quietly summarize value if role == "y2023m07"
scalar f41 = r(sum)
display "y2023m07_mw = " %20.6f f41
* f42 = y2024m07_mw; expected 986.1
quietly summarize value if role == "y2024m07"
scalar f42 = r(sum)
display "y2024m07_mw = " %20.6f f42
* f43 = y2025m07_mw; expected 1529.2
quietly summarize value if role == "y2025m07"
scalar f43 = r(sum)
display "y2025m07_mw = " %20.6f f43
* f44 = m08_mw; expected 4486.5
quietly summarize value if role == "m08"
scalar f44 = r(sum)
display "m08_mw = " %20.6f f44
* f45 = m08_units; expected 129.0
quietly summarize value if role == "m08"
scalar f45 = r(N)
display "m08_units = " %20.6f f45
* f46 = m08_pct; expected 5.559210893153862
scalar f46 = f44/f1*100
display "m08_pct = " %20.6f f46
* f47 = y2023m08_mw; expected 750.8
quietly summarize value if role == "y2023m08"
scalar f47 = r(sum)
display "y2023m08_mw = " %20.6f f47
* f48 = y2024m08_mw; expected 1235.2
quietly summarize value if role == "y2024m08"
scalar f48 = r(sum)
display "y2024m08_mw = " %20.6f f48
* f49 = y2025m08_mw; expected 2500.5
quietly summarize value if role == "y2025m08"
scalar f49 = r(sum)
display "y2025m08_mw = " %20.6f f49
* f50 = m09_mw; expected 5923.3
quietly summarize value if role == "m09"
scalar f50 = r(sum)
display "m09_mw = " %20.6f f50
* f51 = m09_units; expected 149.0
quietly summarize value if role == "m09"
scalar f51 = r(N)
display "m09_units = " %20.6f f51
* f52 = m09_pct; expected 7.339546168152965
scalar f52 = f50/f1*100
display "m09_pct = " %20.6f f52
* f53 = y2023m09_mw; expected 1144.7
quietly summarize value if role == "y2023m09"
scalar f53 = r(sum)
display "y2023m09_mw = " %20.6f f53
* f54 = y2024m09_mw; expected 2292.1
quietly summarize value if role == "y2024m09"
scalar f54 = r(sum)
display "y2024m09_mw = " %20.6f f54
* f55 = y2025m09_mw; expected 2486.5
quietly summarize value if role == "y2025m09"
scalar f55 = r(sum)
display "y2025m09_mw = " %20.6f f55
* f56 = m10_mw; expected 6338.3
quietly summarize value if role == "m10"
scalar f56 = r(sum)
display "m10_mw = " %20.6f f56
* f57 = m10_units; expected 164.0
quietly summarize value if role == "m10"
scalar f57 = r(N)
display "m10_units = " %20.6f f57
* f58 = m10_pct; expected 7.853771626897833
scalar f58 = f56/f1*100
display "m10_pct = " %20.6f f58
* f59 = y2023m10_mw; expected 1796.7
quietly summarize value if role == "y2023m10"
scalar f59 = r(sum)
display "y2023m10_mw = " %20.6f f59
* f60 = y2024m10_mw; expected 2873.5
quietly summarize value if role == "y2024m10"
scalar f60 = r(sum)
display "y2024m10_mw = " %20.6f f60
* f61 = y2025m10_mw; expected 1668.1
quietly summarize value if role == "y2025m10"
scalar f61 = r(sum)
display "y2025m10_mw = " %20.6f f61
* f62 = m11_mw; expected 8939.1
quietly summarize value if role == "m11"
scalar f62 = r(sum)
display "m11_mw = " %20.6f f62
* f63 = m11_units; expected 217.0
quietly summarize value if role == "m11"
scalar f63 = r(N)
display "m11_units = " %20.6f f63
* f64 = m11_pct; expected 11.07641638136447
scalar f64 = f62/f1*100
display "m11_pct = " %20.6f f64
* f65 = y2023m11_mw; expected 1101.4
quietly summarize value if role == "y2023m11"
scalar f65 = r(sum)
display "y2023m11_mw = " %20.6f f65
* f66 = y2024m11_mw; expected 5136.3
quietly summarize value if role == "y2024m11"
scalar f66 = r(sum)
display "y2024m11_mw = " %20.6f f66
* f67 = y2025m11_mw; expected 2701.4
quietly summarize value if role == "y2025m11"
scalar f67 = r(sum)
display "y2025m11_mw = " %20.6f f67
* f68 = m12_mw; expected 18993.1
quietly summarize value if role == "m12"
scalar f68 = r(sum)
display "m12_mw = " %20.6f f68
* f69 = m12_units; expected 545.0
quietly summarize value if role == "m12"
scalar f69 = r(N)
display "m12_units = " %20.6f f69
* f70 = m12_pct; expected 23.534302555390756
scalar f70 = f68/f1*100
display "m12_pct = " %20.6f f70
* f71 = y2023m12_mw; expected 7559.6
quietly summarize value if role == "y2023m12"
scalar f71 = r(sum)
display "y2023m12_mw = " %20.6f f71
* f72 = y2024m12_mw; expected 5737.3
quietly summarize value if role == "y2024m12"
scalar f72 = r(sum)
display "y2024m12_mw = " %20.6f f72
* f73 = y2025m12_mw; expected 5696.2
quietly summarize value if role == "y2025m12"
scalar f73 = r(sum)
display "y2025m12_mw = " %20.6f f73
