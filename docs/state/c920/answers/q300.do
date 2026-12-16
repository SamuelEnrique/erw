* Reprint the figures of question q300 of chain 920 from q300.csv (Stata; not run here).
* How much more electricity does the country use on the first working day after New Year than on New Year's Day itself?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q300.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = nyd_2019; expected 9890602.0
quietly summarize value if role == "nyd2019"
assert r(N) == 1
scalar f1 = r(mean)
display "nyd_2019 = " %20.6f f1
* f2 = fw_2019; expected 11035534.0
quietly summarize value if role == "fw2019"
assert r(N) == 1
scalar f2 = r(mean)
display "fw_2019 = " %20.6f f2
* f3 = ow_2019; expected 11664281.705882354
quietly summarize value if role == "ow2019"
scalar f3 = r(mean)
display "ow_2019 = " %20.6f f3
* f4 = fw_vs_nyd_2019; expected 11.57595867268746
scalar f4 = (f2/f1-1)*100
display "fw_vs_nyd_2019 = " %20.6f f4
* f5 = fw_vs_ow_2019; expected -5.390367977526411
scalar f5 = (f2/f3-1)*100
display "fw_vs_ow_2019 = " %20.6f f5
* f6 = nyd_2020; expected 9889047.0
quietly summarize value if role == "nyd2020"
assert r(N) == 1
scalar f6 = r(mean)
display "nyd_2020 = " %20.6f f6
* f7 = fw_2020; expected 10339231.0
quietly summarize value if role == "fw2020"
assert r(N) == 1
scalar f7 = r(mean)
display "fw_2020 = " %20.6f f7
* f8 = ow_2020; expected 10949359.88235294
quietly summarize value if role == "ow2020"
scalar f8 = r(mean)
display "ow_2020 = " %20.6f f8
* f9 = fw_vs_nyd_2020; expected 4.55234968546514
scalar f9 = (f7/f6-1)*100
display "fw_vs_nyd_2020 = " %20.6f f9
* f10 = fw_vs_ow_2020; expected -5.572279009079651
scalar f10 = (f7/f8-1)*100
display "fw_vs_ow_2020 = " %20.6f f10
* f11 = nyd_2021; expected 10216795.0
quietly summarize value if role == "nyd2021"
assert r(N) == 1
scalar f11 = r(mean)
display "nyd_2021 = " %20.6f f11
* f12 = fw_2021; expected 10873366.0
quietly summarize value if role == "fw2021"
assert r(N) == 1
scalar f12 = r(mean)
display "fw_2021 = " %20.6f f12
* f13 = ow_2021; expected 11258983.8
quietly summarize value if role == "ow2021"
scalar f13 = r(mean)
display "ow_2021 = " %20.6f f13
* f14 = fw_vs_nyd_2021; expected 6.4263890975594595
scalar f14 = (f12/f11-1)*100
display "fw_vs_nyd_2021 = " %20.6f f14
* f15 = fw_vs_ow_2021; expected -3.4249787267657372
scalar f15 = (f12/f13-1)*100
display "fw_vs_ow_2021 = " %20.6f f15
* f16 = nyd_2022; expected 9946170.0
quietly summarize value if role == "nyd2022"
assert r(N) == 1
scalar f16 = r(mean)
display "nyd_2022 = " %20.6f f16
* f17 = fw_2022; expected 11821511.0
quietly summarize value if role == "fw2022"
assert r(N) == 1
scalar f17 = r(mean)
display "fw_2022 = " %20.6f f17
* f18 = ow_2022; expected 11953245.133333333
quietly summarize value if role == "ow2022"
scalar f18 = r(mean)
display "ow_2022 = " %20.6f f18
* f19 = fw_vs_nyd_2022; expected 18.8549059587761
scalar f19 = (f17/f16-1)*100
display "fw_vs_nyd_2022 = " %20.6f f19
* f20 = fw_vs_ow_2022; expected -1.102078405185325
scalar f20 = (f17/f18-1)*100
display "fw_vs_ow_2022 = " %20.6f f20
* f21 = nyd_2023; expected 9389054.0
quietly summarize value if role == "nyd2023"
assert r(N) == 1
scalar f21 = r(mean)
display "nyd_2023 = " %20.6f f21
* f22 = fw_2023; expected 9984103.0
quietly summarize value if role == "fw2023"
assert r(N) == 1
scalar f22 = r(mean)
display "fw_2023 = " %20.6f f22
* f23 = ow_2023; expected 11297421.5625
quietly summarize value if role == "ow2023"
scalar f23 = r(mean)
display "ow_2023 = " %20.6f f23
* f24 = fw_vs_nyd_2023; expected 6.337688546684261
scalar f24 = (f22/f21-1)*100
display "fw_vs_nyd_2023 = " %20.6f f24
* f25 = fw_vs_ow_2023; expected -11.624940746296952
scalar f25 = (f22/f23-1)*100
display "fw_vs_ow_2023 = " %20.6f f25
* f26 = nyd_2024; expected 10655169.0
quietly summarize value if role == "nyd2024"
assert r(N) == 1
scalar f26 = r(mean)
display "nyd_2024 = " %20.6f f26
* f27 = fw_2024; expected 11691464.0
quietly summarize value if role == "fw2024"
assert r(N) == 1
scalar f27 = r(mean)
display "fw_2024 = " %20.6f f27
* f28 = ow_2024; expected 12029093.529411765
quietly summarize value if role == "ow2024"
scalar f28 = r(mean)
display "ow_2024 = " %20.6f f28
* f29 = fw_vs_nyd_2024; expected 9.725749070709245
scalar f29 = (f27/f26-1)*100
display "fw_vs_nyd_2024 = " %20.6f f29
* f30 = fw_vs_ow_2024; expected -2.8067744970661557
scalar f30 = (f27/f28-1)*100
display "fw_vs_ow_2024 = " %20.6f f30
* f31 = nyd_2025; expected 10627495.0
quietly summarize value if role == "nyd2025"
assert r(N) == 1
scalar f31 = r(mean)
display "nyd_2025 = " %20.6f f31
* f32 = fw_2025; expected 11713634.0
quietly summarize value if role == "fw2025"
assert r(N) == 1
scalar f32 = r(mean)
display "fw_2025 = " %20.6f f32
* f33 = ow_2025; expected 12966017.235294119
quietly summarize value if role == "ow2025"
scalar f33 = r(mean)
display "ow_2025 = " %20.6f f33
* f34 = fw_vs_nyd_2025; expected 10.220084789501204
scalar f34 = (f32/f31-1)*100
display "fw_vs_nyd_2025 = " %20.6f f34
* f35 = fw_vs_ow_2025; expected -9.658966300654537
scalar f35 = (f32/f33-1)*100
display "fw_vs_ow_2025 = " %20.6f f35
* f36 = nyd_2026; expected 11459648.0
quietly summarize value if role == "nyd2026"
assert r(N) == 1
scalar f36 = r(mean)
display "nyd_2026 = " %20.6f f36
* f37 = fw_2026; expected 11571294.0
quietly summarize value if role == "fw2026"
assert r(N) == 1
scalar f37 = r(mean)
display "fw_2026 = " %20.6f f37
* f38 = ow_2026; expected 12823432.9375
quietly summarize value if role == "ow2026"
scalar f38 = r(mean)
display "ow_2026 = " %20.6f f38
* f39 = fw_vs_nyd_2026; expected 0.9742533103983542
scalar f39 = (f37/f36-1)*100
display "fw_vs_nyd_2026 = " %20.6f f39
* f40 = fw_vs_ow_2026; expected -9.764459670064852
scalar f40 = (f37/f38-1)*100
display "fw_vs_ow_2026 = " %20.6f f40
