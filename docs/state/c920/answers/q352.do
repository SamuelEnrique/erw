* Reprint the figures of question q352 of chain 920 from q352.csv (Stata; not run here).
* Are fewer drilling rigs at work than a year ago, while the oil keeps coming?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q352.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rigs_2014; expected 1769.0
quietly summarize value if role == "rig2014"
assert r(N) == 1
scalar f1 = r(mean)
display "rigs_2014 = " %20.6f f1
* f2 = oil_2014; expected 228166.0
quietly summarize value if role == "oil2014"
assert r(N) == 1
scalar f2 = r(mean)
display "oil_2014 = " %20.6f f2
* f3 = rigs_2015; expected 1348.0
quietly summarize value if role == "rig2015"
assert r(N) == 1
scalar f3 = r(mean)
display "rigs_2015 = " %20.6f f3
* f4 = oil_2015; expected 265570.0
quietly summarize value if role == "oil2015"
assert r(N) == 1
scalar f4 = r(mean)
display "oil_2015 = " %20.6f f4
* f5 = rigs_2016; expected 532.0
quietly summarize value if role == "rig2016"
assert r(N) == 1
scalar f5 = r(mean)
display "rigs_2016 = " %20.6f f5
* f6 = oil_2016; expected 263112.0
quietly summarize value if role == "oil2016"
assert r(N) == 1
scalar f6 = r(mean)
display "oil_2016 = " %20.6f f6
* f7 = rigs_2017; expected 744.0
quietly summarize value if role == "rig2017"
assert r(N) == 1
scalar f7 = r(mean)
display "rigs_2017 = " %20.6f f7
* f8 = oil_2017; expected 255371.0
quietly summarize value if role == "oil2017"
assert r(N) == 1
scalar f8 = r(mean)
display "oil_2017 = " %20.6f f8
* f9 = rigs_2018; expected 969.0
quietly summarize value if role == "rig2018"
assert r(N) == 1
scalar f9 = r(mean)
display "rigs_2018 = " %20.6f f9
* f10 = oil_2018; expected 288314.0
quietly summarize value if role == "oil2018"
assert r(N) == 1
scalar f10 = r(mean)
display "oil_2018 = " %20.6f f10
* f11 = rigs_2019; expected 1048.0
quietly summarize value if role == "rig2019"
assert r(N) == 1
scalar f11 = r(mean)
display "rigs_2019 = " %20.6f f11
* f12 = oil_2019; expected 327388.0
quietly summarize value if role == "oil2019"
assert r(N) == 1
scalar f12 = r(mean)
display "oil_2019 = " %20.6f f12
* f13 = rigs_2020; expected 790.0
quietly summarize value if role == "rig2020"
assert r(N) == 1
scalar f13 = r(mean)
display "rigs_2020 = " %20.6f f13
* f14 = oil_2020; expected 373519.0
quietly summarize value if role == "oil2020"
assert r(N) == 1
scalar f14 = r(mean)
display "oil_2020 = " %20.6f f14
* f15 = rigs_2021; expected 397.0
quietly summarize value if role == "rig2021"
assert r(N) == 1
scalar f15 = r(mean)
display "rigs_2021 = " %20.6f f15
* f16 = oil_2021; expected 278682.0
quietly summarize value if role == "oil2021"
assert r(N) == 1
scalar f16 = r(mean)
display "oil_2021 = " %20.6f f16
* f17 = rigs_2022; expected 636.0
quietly summarize value if role == "rig2022"
assert r(N) == 1
scalar f17 = r(mean)
display "rigs_2022 = " %20.6f f17
* f18 = oil_2022; expected 322491.0
quietly summarize value if role == "oil2022"
assert r(N) == 1
scalar f18 = r(mean)
display "oil_2022 = " %20.6f f18
* f19 = rigs_2023; expected 758.0
quietly summarize value if role == "rig2023"
assert r(N) == 1
scalar f19 = r(mean)
display "rigs_2023 = " %20.6f f19
* f20 = oil_2023; expected 354071.0
quietly summarize value if role == "oil2023"
assert r(N) == 1
scalar f20 = r(mean)
display "oil_2023 = " %20.6f f20
* f21 = rigs_2024; expected 622.0
quietly summarize value if role == "rig2024"
assert r(N) == 1
scalar f21 = r(mean)
display "rigs_2024 = " %20.6f f21
* f22 = oil_2024; expected 381808.0
quietly summarize value if role == "oil2024"
assert r(N) == 1
scalar f22 = r(mean)
display "oil_2024 = " %20.6f f22
* f23 = rigs_2025; expected 590.0
quietly summarize value if role == "rig2025"
assert r(N) == 1
scalar f23 = r(mean)
display "rigs_2025 = " %20.6f f23
* f24 = oil_2025; expected 371533.0
quietly summarize value if role == "oil2025"
assert r(N) == 1
scalar f24 = r(mean)
display "oil_2025 = " %20.6f f24
* f25 = rigs_2026; expected 551.0
quietly summarize value if role == "rig2026"
assert r(N) == 1
scalar f25 = r(mean)
display "rigs_2026 = " %20.6f f25
* f26 = oil_2026; expected 383894.0
quietly summarize value if role == "oil2026"
assert r(N) == 1
scalar f26 = r(mean)
display "oil_2026 = " %20.6f f26
* f27 = rigs_vs_last; expected -6.610169491525419
scalar f27 = (f25/f23-1)*100
display "rigs_vs_last = " %20.6f f27
* f28 = oil_vs_last; expected 3.327026132268207
scalar f28 = (f26/f24-1)*100
display "oil_vs_last = " %20.6f f28
* f29 = rig_peak; expected 1930.0
quietly summarize value if role == "rig_peak"
assert r(N) == 1
scalar f29 = r(mean)
display "rig_peak = " %20.6f f29
* f30 = rigs_vs_2014; expected -68.85245901639344
scalar f30 = (f25/f1-1)*100
display "rigs_vs_2014 = " %20.6f f30
* f31 = oil_vs_2014; expected 68.25206209514126
scalar f31 = (f26/f2-1)*100
display "oil_vs_2014 = " %20.6f f31
