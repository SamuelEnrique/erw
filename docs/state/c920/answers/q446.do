* Reprint the figures of question q446 of chain 920 from q446.csv (Stata; not run here).
* What does Texas pay to keep power in reserve now, against the years before the batteries came?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q446.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = plain_REGUP_2018; expected 14.51781
quietly summarize value if role == "REGUP_2018"
scalar f1 = r(mean)
display "plain_REGUP_2018 = " %20.6f f1
* f2 = plain_REGUP_2019; expected 25.929250000000003
quietly summarize value if role == "REGUP_2019"
scalar f2 = r(mean)
display "plain_REGUP_2019 = " %20.6f f2
* f3 = plain_REGUP_2020; expected 10.41732
quietly summarize value if role == "REGUP_2020"
scalar f3 = r(mean)
display "plain_REGUP_2020 = " %20.6f f3
* f4 = plain_REGUP_2021; expected 313.59573
quietly summarize value if role == "REGUP_2021"
scalar f4 = r(mean)
display "plain_REGUP_2021 = " %20.6f f4
* f5 = plain_REGUP_2022; expected 21.4994
quietly summarize value if role == "REGUP_2022"
scalar f5 = r(mean)
display "plain_REGUP_2022 = " %20.6f f5
* f6 = plain_REGUP_2023; expected 30.75102
quietly summarize value if role == "REGUP_2023"
scalar f6 = r(mean)
display "plain_REGUP_2023 = " %20.6f f6
* f7 = plain_REGUP_2024; expected 6.63681
quietly summarize value if role == "REGUP_2024"
scalar f7 = r(mean)
display "plain_REGUP_2024 = " %20.6f f7
* f8 = plain_REGUP_2025; expected 2.96127
quietly summarize value if role == "REGUP_2025"
scalar f8 = r(mean)
display "plain_REGUP_2025 = " %20.6f f8
* f9 = plain_REGUP_2026; expected 2.05852
quietly summarize value if role == "REGUP_2026"
scalar f9 = r(mean)
display "plain_REGUP_2026 = " %20.6f f9
* f10 = plain_REGDN_2018; expected 4.35359
quietly summarize value if role == "REGDN_2018"
scalar f10 = r(mean)
display "plain_REGDN_2018 = " %20.6f f10
* f11 = plain_REGDN_2019; expected 8.218720000000001
quietly summarize value if role == "REGDN_2019"
scalar f11 = r(mean)
display "plain_REGDN_2019 = " %20.6f f11
* f12 = plain_REGDN_2020; expected 7.07643
quietly summarize value if role == "REGDN_2020"
scalar f12 = r(mean)
display "plain_REGDN_2020 = " %20.6f f12
* f13 = plain_REGDN_2021; expected 120.99098
quietly summarize value if role == "REGDN_2021"
scalar f13 = r(mean)
display "plain_REGDN_2021 = " %20.6f f13
* f14 = plain_REGDN_2022; expected 9.03203
quietly summarize value if role == "REGDN_2022"
scalar f14 = r(mean)
display "plain_REGDN_2022 = " %20.6f f14
* f15 = plain_REGDN_2023; expected 15.74717
quietly summarize value if role == "REGDN_2023"
scalar f15 = r(mean)
display "plain_REGDN_2023 = " %20.6f f15
* f16 = plain_REGDN_2024; expected 3.82641
quietly summarize value if role == "REGDN_2024"
scalar f16 = r(mean)
display "plain_REGDN_2024 = " %20.6f f16
* f17 = plain_REGDN_2025; expected 1.5766399999999998
quietly summarize value if role == "REGDN_2025"
scalar f17 = r(mean)
display "plain_REGDN_2025 = " %20.6f f17
* f18 = plain_REGDN_2026; expected 1.3320500000000002
quietly summarize value if role == "REGDN_2026"
scalar f18 = r(mean)
display "plain_REGDN_2026 = " %20.6f f18
* f19 = plain_RRS_2018; expected 18.87975
quietly summarize value if role == "RRS_2018"
scalar f19 = r(mean)
display "plain_RRS_2018 = " %20.6f f19
* f20 = plain_RRS_2019; expected 31.49499
quietly summarize value if role == "RRS_2019"
scalar f20 = r(mean)
display "plain_RRS_2019 = " %20.6f f20
* f21 = plain_RRS_2020; expected 11.27673
quietly summarize value if role == "RRS_2020"
scalar f21 = r(mean)
display "plain_RRS_2020 = " %20.6f f21
* f22 = plain_RRS_2021; expected 401.47940000000006
quietly summarize value if role == "RRS_2021"
scalar f22 = r(mean)
display "plain_RRS_2021 = " %20.6f f22
* f23 = plain_RRS_2022; expected 19.749299999999998
quietly summarize value if role == "RRS_2022"
scalar f23 = r(mean)
display "plain_RRS_2022 = " %20.6f f23
* f24 = plain_RRS_2023; expected 24.29839
quietly summarize value if role == "RRS_2023"
scalar f24 = r(mean)
display "plain_RRS_2023 = " %20.6f f24
* f25 = plain_RRS_2024; expected 6.351249999999999
quietly summarize value if role == "RRS_2024"
scalar f25 = r(mean)
display "plain_RRS_2024 = " %20.6f f25
* f26 = plain_RRS_2025; expected 2.78718
quietly summarize value if role == "RRS_2025"
scalar f26 = r(mean)
display "plain_RRS_2025 = " %20.6f f26
* f27 = plain_RRS_2026; expected 1.57418
quietly summarize value if role == "RRS_2026"
scalar f27 = r(mean)
display "plain_RRS_2026 = " %20.6f f27
* f28 = plain_NSPIN_2018; expected 8.81822
quietly summarize value if role == "NSPIN_2018"
scalar f28 = r(mean)
display "plain_NSPIN_2018 = " %20.6f f28
* f29 = plain_NSPIN_2019; expected 17.43272
quietly summarize value if role == "NSPIN_2019"
scalar f29 = r(mean)
display "plain_NSPIN_2019 = " %20.6f f29
* f30 = plain_NSPIN_2020; expected 4.58419
quietly summarize value if role == "NSPIN_2020"
scalar f30 = r(mean)
display "plain_NSPIN_2020 = " %20.6f f30
* f31 = plain_NSPIN_2021; expected 171.26650999999998
quietly summarize value if role == "NSPIN_2021"
scalar f31 = r(mean)
display "plain_NSPIN_2021 = " %20.6f f31
* f32 = plain_NSPIN_2022; expected 22.15138
quietly summarize value if role == "NSPIN_2022"
scalar f32 = r(mean)
display "plain_NSPIN_2022 = " %20.6f f32
* f33 = plain_NSPIN_2023; expected 21.659
quietly summarize value if role == "NSPIN_2023"
scalar f33 = r(mean)
display "plain_NSPIN_2023 = " %20.6f f33
* f34 = plain_NSPIN_2024; expected 6.99221
quietly summarize value if role == "NSPIN_2024"
scalar f34 = r(mean)
display "plain_NSPIN_2024 = " %20.6f f34
* f35 = plain_NSPIN_2025; expected 2.84394
quietly summarize value if role == "NSPIN_2025"
scalar f35 = r(mean)
display "plain_NSPIN_2025 = " %20.6f f35
* f36 = plain_NSPIN_2026; expected 4.21014
quietly summarize value if role == "NSPIN_2026"
scalar f36 = r(mean)
display "plain_NSPIN_2026 = " %20.6f f36
* f37 = plain_ECRS_2024; expected 9.41733
quietly summarize value if role == "ECRS_2024"
scalar f37 = r(mean)
display "plain_ECRS_2024 = " %20.6f f37
* f38 = plain_ECRS_2025; expected 2.51206
quietly summarize value if role == "ECRS_2025"
scalar f38 = r(mean)
display "plain_ECRS_2025 = " %20.6f f38
* f39 = plain_ECRS_2026; expected 1.9464200000000003
quietly summarize value if role == "ECRS_2026"
scalar f39 = r(mean)
display "plain_ECRS_2026 = " %20.6f f39
