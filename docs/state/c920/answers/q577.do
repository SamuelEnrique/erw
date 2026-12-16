* Reprint the figures of question q577 of chain 920 from q577.csv (Stata; not run here).
* Did Texas pay more or less in 2026 to keep power in reserve than in 2023?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q577.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rrs_mean_2026; expected 1.5736983498349835
quietly summarize value if role == "RRS2026"
scalar f1 = r(mean)
display "rrs_mean_2026 = " %20.6f f1
* f2 = rrs_days_2026; expected 303.0
quietly summarize value if role == "RRS2026"
scalar f2 = r(N)
display "rrs_days_2026 = " %20.6f f2
* f3 = rrs_mean_2023; expected 24.516337293729375
quietly summarize value if role == "RRS2023"
scalar f3 = r(mean)
display "rrs_mean_2023 = " %20.6f f3
* f4 = rrs_days_2023; expected 303.0
quietly summarize value if role == "RRS2023"
scalar f4 = r(N)
display "rrs_days_2023 = " %20.6f f4
* f5 = rrs_change_pct; expected -93.58102178567475
scalar f5 = (f1/f3-1)*100
display "rrs_change_pct = " %20.6f f5
* f6 = regup_mean_2026; expected 2.058222442244224
quietly summarize value if role == "REGUP2026"
scalar f6 = r(mean)
display "regup_mean_2026 = " %20.6f f6
* f7 = regup_days_2026; expected 303.0
quietly summarize value if role == "REGUP2026"
scalar f7 = r(N)
display "regup_days_2026 = " %20.6f f7
* f8 = regup_mean_2023; expected 31.063529702970296
quietly summarize value if role == "REGUP2023"
scalar f8 = r(mean)
display "regup_mean_2023 = " %20.6f f8
* f9 = regup_days_2023; expected 303.0
quietly summarize value if role == "REGUP2023"
scalar f9 = r(N)
display "regup_days_2023 = " %20.6f f9
* f10 = regup_change_pct; expected -93.37415141831929
scalar f10 = (f6/f8-1)*100
display "regup_change_pct = " %20.6f f10
* f11 = regdn_mean_2026; expected 1.3196369636963696
quietly summarize value if role == "REGDN2026"
scalar f11 = r(mean)
display "regdn_mean_2026 = " %20.6f f11
* f12 = regdn_days_2026; expected 303.0
quietly summarize value if role == "REGDN2026"
scalar f12 = r(N)
display "regdn_days_2026 = " %20.6f f12
* f13 = regdn_mean_2023; expected 15.867741254125411
quietly summarize value if role == "REGDN2023"
scalar f13 = r(mean)
display "regdn_mean_2023 = " %20.6f f13
* f14 = regdn_days_2023; expected 303.0
quietly summarize value if role == "REGDN2023"
scalar f14 = r(N)
display "regdn_days_2023 = " %20.6f f14
* f15 = regdn_change_pct; expected -91.68352355535619
scalar f15 = (f11/f13-1)*100
display "regdn_change_pct = " %20.6f f15
* f16 = nspin_mean_2026; expected 4.166903630363036
quietly summarize value if role == "NSPIN2026"
scalar f16 = r(mean)
display "nspin_mean_2026 = " %20.6f f16
* f17 = nspin_days_2026; expected 303.0
quietly summarize value if role == "NSPIN2026"
scalar f17 = r(N)
display "nspin_days_2026 = " %20.6f f17
* f18 = nspin_mean_2023; expected 21.807913531353137
quietly summarize value if role == "NSPIN2023"
scalar f18 = r(mean)
display "nspin_mean_2023 = " %20.6f f18
* f19 = nspin_days_2023; expected 303.0
quietly summarize value if role == "NSPIN2023"
scalar f19 = r(N)
display "nspin_days_2023 = " %20.6f f19
* f20 = nspin_change_pct; expected -80.89269922878088
scalar f20 = (f16/f18-1)*100
display "nspin_change_pct = " %20.6f f20
* f21 = ecrs_mean_2026; expected 1.942397689768977
quietly summarize value if role == "ECRS2026"
scalar f21 = r(mean)
display "ecrs_mean_2026 = " %20.6f f21
* f22 = ecrs_days_2026; expected 303.0
quietly summarize value if role == "ECRS2026"
scalar f22 = r(N)
display "ecrs_days_2026 = " %20.6f f22
* f23 = ecrs_mean_2023; expected 80.60496643356643
quietly summarize value if role == "ECRS2023"
scalar f23 = r(mean)
display "ecrs_mean_2023 = " %20.6f f23
* f24 = ecrs_days_2023; expected 143.0
quietly summarize value if role == "ECRS2023"
scalar f24 = r(N)
display "ecrs_days_2023 = " %20.6f f24
* f25 = rrs_mean_2018; expected 19.046827722772278
quietly summarize value if role == "RRS2018"
scalar f25 = r(mean)
display "rrs_mean_2018 = " %20.6f f25
* f26 = rrs_days_2018; expected 303.0
quietly summarize value if role == "RRS2018"
scalar f26 = r(N)
display "rrs_days_2018 = " %20.6f f26
* f27 = rrs_mean_2019; expected 31.680881518151814
quietly summarize value if role == "RRS2019"
scalar f27 = r(mean)
display "rrs_mean_2019 = " %20.6f f27
* f28 = rrs_days_2019; expected 303.0
quietly summarize value if role == "RRS2019"
scalar f28 = r(N)
display "rrs_days_2019 = " %20.6f f28
* f29 = rrs_mean_2020; expected 11.30475625
quietly summarize value if role == "RRS2020"
scalar f29 = r(mean)
display "rrs_mean_2020 = " %20.6f f29
* f30 = rrs_days_2020; expected 304.0
quietly summarize value if role == "RRS2020"
scalar f30 = r(N)
display "rrs_days_2020 = " %20.6f f30
* f31 = rrs_mean_2021; expected 372.73057788778874
quietly summarize value if role == "RRS2021"
scalar f31 = r(mean)
display "rrs_mean_2021 = " %20.6f f31
* f32 = rrs_days_2021; expected 303.0
quietly summarize value if role == "RRS2021"
scalar f32 = r(N)
display "rrs_days_2021 = " %20.6f f32
* f33 = rrs_mean_2022; expected 19.902051485148515
quietly summarize value if role == "RRS2022"
scalar f33 = r(mean)
display "rrs_mean_2022 = " %20.6f f33
* f34 = rrs_days_2022; expected 303.0
quietly summarize value if role == "RRS2022"
scalar f34 = r(N)
display "rrs_days_2022 = " %20.6f f34
* f35 = rrs_mean_2024; expected 6.402617434210526
quietly summarize value if role == "RRS2024"
scalar f35 = r(mean)
display "rrs_mean_2024 = " %20.6f f35
* f36 = rrs_days_2024; expected 304.0
quietly summarize value if role == "RRS2024"
scalar f36 = r(N)
display "rrs_days_2024 = " %20.6f f36
* f37 = rrs_mean_2025; expected 2.791816501650165
quietly summarize value if role == "RRS2025"
scalar f37 = r(mean)
display "rrs_mean_2025 = " %20.6f f37
* f38 = rrs_days_2025; expected 303.0
quietly summarize value if role == "RRS2025"
scalar f38 = r(N)
display "rrs_days_2025 = " %20.6f f38
* f39 = regup_mean_2018; expected 14.66703498349835
quietly summarize value if role == "REGUP2018"
scalar f39 = r(mean)
display "regup_mean_2018 = " %20.6f f39
* f40 = regup_days_2018; expected 303.0
quietly summarize value if role == "REGUP2018"
scalar f40 = r(N)
display "regup_days_2018 = " %20.6f f40
* f41 = regup_mean_2019; expected 26.120781848184816
quietly summarize value if role == "REGUP2019"
scalar f41 = r(mean)
display "regup_mean_2019 = " %20.6f f41
* f42 = regup_days_2019; expected 303.0
quietly summarize value if role == "REGUP2019"
scalar f42 = r(N)
display "regup_days_2019 = " %20.6f f42
* f43 = regup_mean_2020; expected 10.457431249999999
quietly summarize value if role == "REGUP2020"
scalar f43 = r(mean)
display "regup_mean_2020 = " %20.6f f43
* f44 = regup_days_2020; expected 304.0
quietly summarize value if role == "REGUP2020"
scalar f44 = r(N)
display "regup_days_2020 = " %20.6f f44
* f45 = regup_mean_2021; expected 291.2852118811881
quietly summarize value if role == "REGUP2021"
scalar f45 = r(mean)
display "regup_mean_2021 = " %20.6f f45
* f46 = regup_days_2021; expected 303.0
quietly summarize value if role == "REGUP2021"
scalar f46 = r(N)
display "regup_days_2021 = " %20.6f f46
* f47 = regup_mean_2022; expected 21.657004620462047
quietly summarize value if role == "REGUP2022"
scalar f47 = r(mean)
display "regup_mean_2022 = " %20.6f f47
* f48 = regup_days_2022; expected 303.0
quietly summarize value if role == "REGUP2022"
scalar f48 = r(N)
display "regup_days_2022 = " %20.6f f48
* f49 = regup_mean_2024; expected 6.680958552631579
quietly summarize value if role == "REGUP2024"
scalar f49 = r(mean)
display "regup_mean_2024 = " %20.6f f49
* f50 = regup_days_2024; expected 304.0
quietly summarize value if role == "REGUP2024"
scalar f50 = r(N)
display "regup_days_2024 = " %20.6f f50
* f51 = regup_mean_2025; expected 2.9668247524752474
quietly summarize value if role == "REGUP2025"
scalar f51 = r(mean)
display "regup_mean_2025 = " %20.6f f51
* f52 = regup_days_2025; expected 303.0
quietly summarize value if role == "REGUP2025"
scalar f52 = r(N)
display "regup_days_2025 = " %20.6f f52
