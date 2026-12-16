* Reprint the figures of question q378 of chain 920 from q378.csv (Stata; not run here).
* Did the world prices of oil, natural gas and coal fall in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q378.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = crude_oil_average_2022; expected 101.04444444444444
quietly summarize value if role == "crude_oil_average_2022"
scalar f1 = r(mean)
display "crude_oil_average_2022 = " %20.6f f1
* f2 = crude_oil_average_2025; expected 69.19999999999999
quietly summarize value if role == "crude_oil_average_2025"
scalar f2 = r(mean)
display "crude_oil_average_2025 = " %20.6f f2
* f3 = crude_oil_average_2026; expected 86.64444444444445
quietly summarize value if role == "crude_oil_average_2026"
scalar f3 = r(mean)
display "crude_oil_average_2026 = " %20.6f f3
* f4 = crude_oil_average_vs_2025; expected 25.208734746307027
scalar f4 = (f3/f2-1)*100
display "crude_oil_average_vs_2025 = " %20.6f f4
* f5 = crude_oil_average_vs_2022; expected -14.25115460743347
scalar f5 = (f3/f1-1)*100
display "crude_oil_average_vs_2022 = " %20.6f f5
* f6 = natural_gas_us_2022; expected 6.668888888888889
quietly summarize value if role == "natural_gas_us_2022"
scalar f6 = r(mean)
display "natural_gas_us_2022 = " %20.6f f6
* f7 = natural_gas_us_2025; expected 3.451111111111111
quietly summarize value if role == "natural_gas_us_2025"
scalar f7 = r(mean)
display "natural_gas_us_2025 = " %20.6f f7
* f8 = natural_gas_us_2026; expected 3.5233333333333334
quietly summarize value if role == "natural_gas_us_2026"
scalar f8 = r(mean)
display "natural_gas_us_2026 = " %20.6f f8
* f9 = natural_gas_us_vs_2025; expected 2.092723760463633
scalar f9 = (f8/f7-1)*100
display "natural_gas_us_vs_2025 = " %20.6f f9
* f10 = natural_gas_us_vs_2022; expected -47.16761079640119
scalar f10 = (f8/f6-1)*100
display "natural_gas_us_vs_2022 = " %20.6f f10
* f11 = natural_gas_europe_2022; expected 41.47555555555556
quietly summarize value if role == "natural_gas_europe_2022"
scalar f11 = r(mean)
display "natural_gas_europe_2022 = " %20.6f f11
* f12 = natural_gas_europe_2025; expected 12.527777777777779
quietly summarize value if role == "natural_gas_europe_2025"
scalar f12 = r(mean)
display "natural_gas_europe_2025 = " %20.6f f12
* f13 = natural_gas_europe_2026; expected 16.916666666666668
quietly summarize value if role == "natural_gas_europe_2026"
scalar f13 = r(mean)
display "natural_gas_europe_2026 = " %20.6f f13
* f14 = natural_gas_europe_vs_2025; expected 35.033259423503324
scalar f14 = (f13/f12-1)*100
display "natural_gas_europe_vs_2025 = " %20.6f f14
* f15 = natural_gas_europe_vs_2022; expected -59.212923274753535
scalar f15 = (f13/f11-1)*100
display "natural_gas_europe_vs_2022 = " %20.6f f15
* f16 = liquefied_natural_gas_japan_2022; expected 17.68
quietly summarize value if role == "liquefied_natural_gas_japan_2022"
scalar f16 = r(mean)
display "liquefied_natural_gas_japan_2022 = " %20.6f f16
* f17 = liquefied_natural_gas_japan_2025; expected 12.317777777777778
quietly summarize value if role == "liquefied_natural_gas_japan_2025"
scalar f17 = r(mean)
display "liquefied_natural_gas_japan_2025 = " %20.6f f17
* f18 = liquefied_natural_gas_japan_2026; expected 13.102222222222222
quietly summarize value if role == "liquefied_natural_gas_japan_2026"
scalar f18 = r(mean)
display "liquefied_natural_gas_japan_2026 = " %20.6f f18
* f19 = liquefied_natural_gas_japan_vs_2025; expected 6.368392567201875
scalar f19 = (f18/f17-1)*100
display "liquefied_natural_gas_japan_vs_2025 = " %20.6f f19
* f20 = liquefied_natural_gas_japan_vs_2022; expected -25.89240824534942
scalar f20 = (f18/f16-1)*100
display "liquefied_natural_gas_japan_vs_2022 = " %20.6f f20
* f21 = coal_australian_2022; expected 336.4111111111111
quietly summarize value if role == "coal_australian_2022"
scalar f21 = r(mean)
display "coal_australian_2022 = " %20.6f f21
* f22 = coal_australian_2025; expected 108.1
quietly summarize value if role == "coal_australian_2025"
scalar f22 = r(mean)
display "coal_australian_2025 = " %20.6f f22
* f23 = coal_australian_2026; expected 131.92222222222222
quietly summarize value if role == "coal_australian_2026"
scalar f23 = r(mean)
display "coal_australian_2026 = " %20.6f f23
* f24 = coal_australian_vs_2025; expected 22.037208346181526
scalar f24 = (f23/f22-1)*100
display "coal_australian_vs_2025 = " %20.6f f24
* f25 = coal_australian_vs_2022; expected -60.78541467120257
scalar f25 = (f23/f21-1)*100
display "coal_australian_vs_2022 = " %20.6f f25
