* Reprint the figures of question q665 of chain 920 from q665.csv (Stata; not run here).
* Which American grid has the most batteries running at the end of 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q665.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mw_CAISO; expected 17265.5
quietly summarize value if role == "mw_CAISO"
scalar f1 = r(sum)
display "mw_CAISO = " %20.6f f1
* f2 = mw_ERCOT; expected 19604.9
quietly summarize value if role == "mw_ERCOT"
scalar f2 = r(sum)
display "mw_ERCOT = " %20.6f f2
* f3 = mw_ISO-NE; expected 1026.6
quietly summarize value if role == "mw_ISO-NE"
scalar f3 = r(sum)
display "mw_ISO-NE = " %20.6f f3
* f4 = mw_MISO; expected 1175.9
quietly summarize value if role == "mw_MISO"
scalar f4 = r(sum)
display "mw_MISO = " %20.6f f4
* f5 = mw_NYISO; expected 268.7
quietly summarize value if role == "mw_NYISO"
scalar f5 = r(sum)
display "mw_NYISO = " %20.6f f5
* f6 = mw_PJM; expected 694.7
quietly summarize value if role == "mw_PJM"
scalar f6 = r(sum)
display "mw_PJM = " %20.6f f6
* f7 = mw_SPP; expected 490.5
quietly summarize value if role == "mw_SPP"
scalar f7 = r(sum)
display "mw_SPP = " %20.6f f7
* f8 = mw_none; expected 16245.4
quietly summarize value if role == "mw_none"
scalar f8 = r(sum)
display "mw_none = " %20.6f f8
* f9 = mwh_CAISO; expected 59726.3
quietly summarize value if role == "mwh_CAISO"
scalar f9 = r(sum)
display "mwh_CAISO = " %20.6f f9
* f10 = mwh_ERCOT; expected 33020.6
quietly summarize value if role == "mwh_ERCOT"
scalar f10 = r(sum)
display "mwh_ERCOT = " %20.6f f10
* f11 = mwh_ISO-NE; expected 2130.8
quietly summarize value if role == "mwh_ISO-NE"
scalar f11 = r(sum)
display "mwh_ISO-NE = " %20.6f f11
* f12 = mwh_MISO; expected 3449.9
quietly summarize value if role == "mwh_MISO"
scalar f12 = r(sum)
display "mwh_MISO = " %20.6f f12
* f13 = mwh_NYISO; expected 760.6
quietly summarize value if role == "mwh_NYISO"
scalar f13 = r(sum)
display "mwh_NYISO = " %20.6f f13
* f14 = mwh_PJM; expected 1564.9
quietly summarize value if role == "mwh_PJM"
scalar f14 = r(sum)
display "mwh_PJM = " %20.6f f14
* f15 = mwh_SPP; expected 1609.5
quietly summarize value if role == "mwh_SPP"
scalar f15 = r(sum)
display "mwh_SPP = " %20.6f f15
* f16 = mwh_none; expected 54231.5
quietly summarize value if role == "mwh_none"
scalar f16 = r(sum)
display "mwh_none = " %20.6f f16
* f17 = mw_started_CAISO_2012; expected 1.5
quietly summarize value if role == "oy_CAISO_2012"
scalar f17 = r(sum)
display "mw_started_CAISO_2012 = " %20.6f f17
* f18 = mw_started_CAISO_2014; expected 2.0
quietly summarize value if role == "oy_CAISO_2014"
scalar f18 = r(sum)
display "mw_started_CAISO_2014 = " %20.6f f18
* f19 = mw_started_CAISO_2015; expected 3.0
quietly summarize value if role == "oy_CAISO_2015"
scalar f19 = r(sum)
display "mw_started_CAISO_2015 = " %20.6f f19
* f20 = mw_started_CAISO_2016; expected 62.0
quietly summarize value if role == "oy_CAISO_2016"
scalar f20 = r(sum)
display "mw_started_CAISO_2016 = " %20.6f f20
* f21 = mw_started_CAISO_2017; expected 43.5
quietly summarize value if role == "oy_CAISO_2017"
scalar f21 = r(sum)
display "mw_started_CAISO_2017 = " %20.6f f21
* f22 = mw_started_CAISO_2018; expected 52.1
quietly summarize value if role == "oy_CAISO_2018"
scalar f22 = r(sum)
display "mw_started_CAISO_2018 = " %20.6f f22
* f23 = mw_started_CAISO_2019; expected 17.1
quietly summarize value if role == "oy_CAISO_2019"
scalar f23 = r(sum)
display "mw_started_CAISO_2019 = " %20.6f f23
* f24 = mw_started_CAISO_2020; expected 361.1
quietly summarize value if role == "oy_CAISO_2020"
scalar f24 = r(sum)
display "mw_started_CAISO_2020 = " %20.6f f24
* f25 = mw_started_CAISO_2021; expected 1646.1
quietly summarize value if role == "oy_CAISO_2021"
scalar f25 = r(sum)
display "mw_started_CAISO_2021 = " %20.6f f25
* f26 = mw_started_CAISO_2022; expected 2492.8
quietly summarize value if role == "oy_CAISO_2022"
scalar f26 = r(sum)
display "mw_started_CAISO_2022 = " %20.6f f26
* f27 = mw_started_CAISO_2023; expected 3121.7
quietly summarize value if role == "oy_CAISO_2023"
scalar f27 = r(sum)
display "mw_started_CAISO_2023 = " %20.6f f27
* f28 = mw_started_CAISO_2024; expected 3638.9
quietly summarize value if role == "oy_CAISO_2024"
scalar f28 = r(sum)
display "mw_started_CAISO_2024 = " %20.6f f28
* f29 = mw_started_CAISO_2025; expected 4335.5
quietly summarize value if role == "oy_CAISO_2025"
scalar f29 = r(sum)
display "mw_started_CAISO_2025 = " %20.6f f29
* f30 = mw_started_CAISO_2026; expected 1488.2
quietly summarize value if role == "oy_CAISO_2026"
scalar f30 = r(sum)
display "mw_started_CAISO_2026 = " %20.6f f30
* f31 = mw_started_ERCOT_2012; expected 36.0
quietly summarize value if role == "oy_ERCOT_2012"
scalar f31 = r(sum)
display "mw_started_ERCOT_2012 = " %20.6f f31
* f32 = mw_started_ERCOT_2017; expected 30.0
quietly summarize value if role == "oy_ERCOT_2017"
scalar f32 = r(sum)
display "mw_started_ERCOT_2017 = " %20.6f f32
* f33 = mw_started_ERCOT_2018; expected 21.3
quietly summarize value if role == "oy_ERCOT_2018"
scalar f33 = r(sum)
display "mw_started_ERCOT_2018 = " %20.6f f33
* f34 = mw_started_ERCOT_2019; expected 19.9
quietly summarize value if role == "oy_ERCOT_2019"
scalar f34 = r(sum)
display "mw_started_ERCOT_2019 = " %20.6f f34
* f35 = mw_started_ERCOT_2020; expected 111.2
quietly summarize value if role == "oy_ERCOT_2020"
scalar f35 = r(sum)
display "mw_started_ERCOT_2020 = " %20.6f f35
* f36 = mw_started_ERCOT_2021; expected 602.5
quietly summarize value if role == "oy_ERCOT_2021"
scalar f36 = r(sum)
display "mw_started_ERCOT_2021 = " %20.6f f36
* f37 = mw_started_ERCOT_2022; expected 1309.1000000000001
quietly summarize value if role == "oy_ERCOT_2022"
scalar f37 = r(sum)
display "mw_started_ERCOT_2022 = " %20.6f f37
* f38 = mw_started_ERCOT_2023; expected 2043.5
quietly summarize value if role == "oy_ERCOT_2023"
scalar f38 = r(sum)
display "mw_started_ERCOT_2023 = " %20.6f f38
* f39 = mw_started_ERCOT_2024; expected 4120.3
quietly summarize value if role == "oy_ERCOT_2024"
scalar f39 = r(sum)
display "mw_started_ERCOT_2024 = " %20.6f f39
* f40 = mw_started_ERCOT_2025; expected 5615.5
quietly summarize value if role == "oy_ERCOT_2025"
scalar f40 = r(sum)
display "mw_started_ERCOT_2025 = " %20.6f f40
* f41 = mw_started_ERCOT_2026; expected 5695.6
quietly summarize value if role == "oy_ERCOT_2026"
scalar f41 = r(sum)
display "mw_started_ERCOT_2026 = " %20.6f f41
* f42 = hours_ERCOT; expected 1.6843034139424327
scalar f42 = f10/f2
display "hours_ERCOT = " %20.6f f42
* f43 = hours_CAISO; expected 3.459285859083143
scalar f43 = f9/f1
display "hours_CAISO = " %20.6f f43
* f44 = hours_ISO-NE; expected 2.075589323982077
scalar f44 = f11/f3
display "hours_ISO-NE = " %20.6f f44
* f45 = hours_MISO; expected 2.9338379113870228
scalar f45 = f12/f4
display "hours_MISO = " %20.6f f45
* f46 = hours_NYISO; expected 2.8306661704503164
scalar f46 = f13/f5
display "hours_NYISO = " %20.6f f46
* f47 = hours_PJM; expected 2.2526270332517635
scalar f47 = f14/f6
display "hours_PJM = " %20.6f f47
* f48 = hours_SPP; expected 3.2813455657492354
scalar f48 = f15/f7
display "hours_SPP = " %20.6f f48
* f49 = hours_none; expected 3.33826806357492
scalar f49 = f16/f8
display "hours_none = " %20.6f f49
