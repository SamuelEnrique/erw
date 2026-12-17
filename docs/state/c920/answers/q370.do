* Reprint the figures of question q370 of chain 920 from q370.csv (Stata; not run here).
* How much did the federal government collect from oil, gas and coal on public land and offshore in 2025?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q370.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd_2024; expected 14605027217.630001
quietly summarize value if role == "y2024"
scalar f1 = r(sum)
display "usd_2024 = " %20.6f f1
* f2 = usd_2025; expected 13654047137.41
quietly summarize value if role == "y2025"
scalar f2 = r(sum)
display "usd_2025 = " %20.6f f2
* f3 = ytd_2025; expected 9061864217.55
quietly summarize value if role == "ytd2025"
scalar f3 = r(sum)
display "ytd_2025 = " %20.6f f3
* f4 = ytd_2026; expected 16583759572.92
quietly summarize value if role == "ytd2026"
scalar f4 = r(sum)
display "ytd_2026 = " %20.6f f4
* f5 = ytd_2025_bonus; expected 133640758.23
quietly summarize value if role == "rt2025_bonus"
scalar f5 = r(sum)
display "ytd_2025_bonus = " %20.6f f5
* f6 = ytd_2026_bonus; expected 4997788405.8
quietly summarize value if role == "rt2026_bonus"
scalar f6 = r(sum)
display "ytd_2026_bonus = " %20.6f f6
* f7 = ytd_2025_civil; expected 3055675.88
quietly summarize value if role == "rt2025_civil"
scalar f7 = r(sum)
display "ytd_2025_civil = " %20.6f f7
* f8 = ytd_2026_civil; expected 1144168.22
quietly summarize value if role == "rt2026_civil"
scalar f8 = r(sum)
display "ytd_2026_civil = " %20.6f f8
* f9 = ytd_2025_inspection; expected 17391794.68
quietly summarize value if role == "rt2025_inspection"
scalar f9 = r(sum)
display "ytd_2025_inspection = " %20.6f f9
* f10 = ytd_2026_inspection; expected 15497378.82
quietly summarize value if role == "rt2026_inspection"
scalar f10 = r(sum)
display "ytd_2026_inspection = " %20.6f f10
* f11 = ytd_2025_other; expected 95429891.38
quietly summarize value if role == "rt2025_other"
scalar f11 = r(sum)
display "ytd_2025_other = " %20.6f f11
* f12 = ytd_2026_other; expected 196516594.47
quietly summarize value if role == "rt2026_other"
scalar f12 = r(sum)
display "ytd_2026_other = " %20.6f f12
* f13 = ytd_2025_rents; expected 89706711.13
quietly summarize value if role == "rt2025_rents"
scalar f13 = r(sum)
display "ytd_2025_rents = " %20.6f f13
* f14 = ytd_2026_rents; expected 89904058.54
quietly summarize value if role == "rt2026_rents"
scalar f14 = r(sum)
display "ytd_2026_rents = " %20.6f f14
* f15 = ytd_2025_royalties; expected 8722639386.25
quietly summarize value if role == "rt2025_royalties"
scalar f15 = r(sum)
display "ytd_2025_royalties = " %20.6f f15
* f16 = ytd_2026_royalties; expected 11282908967.07
quietly summarize value if role == "rt2026_royalties"
scalar f16 = r(sum)
display "ytd_2026_royalties = " %20.6f f16
* f17 = usd_2025_carbon; expected 31154121.95
quietly summarize value if role == "c2025_carbon"
scalar f17 = r(sum)
display "usd_2025_carbon = " %20.6f f17
* f18 = usd_2025_clay; expected 691.39
quietly summarize value if role == "c2025_clay"
scalar f18 = r(sum)
display "usd_2025_clay = " %20.6f f18
* f19 = usd_2025_coal; expected 347152055.72
quietly summarize value if role == "c2025_coal"
scalar f19 = r(sum)
display "usd_2025_coal = " %20.6f f19
* f20 = usd_2025_copper; expected 1489730.67
quietly summarize value if role == "c2025_copper"
scalar f20 = r(sum)
display "usd_2025_copper = " %20.6f f20
* f21 = usd_2025_gas; expected 1024858434.24
quietly summarize value if role == "c2025_gas"
scalar f21 = r(sum)
display "usd_2025_gas = " %20.6f f21
* f22 = usd_2025_geothermal; expected 37863687.93
quietly summarize value if role == "c2025_geothermal"
scalar f22 = r(sum)
display "usd_2025_geothermal = " %20.6f f22
* f23 = usd_2025_gilsonite; expected 1583330.68
quietly summarize value if role == "c2025_gilsonite"
scalar f23 = r(sum)
display "usd_2025_gilsonite = " %20.6f f23
* f24 = usd_2025_gold; expected 0.0
quietly summarize value if role == "c2025_gold"
scalar f24 = r(sum)
display "usd_2025_gold = " %20.6f f24
* f25 = usd_2025_hardrock; expected 87773.75
quietly summarize value if role == "c2025_hardrock"
scalar f25 = r(sum)
display "usd_2025_hardrock = " %20.6f f25
* f26 = usd_2025_lead; expected 4335238.27
quietly summarize value if role == "c2025_lead"
scalar f26 = r(sum)
display "usd_2025_lead = " %20.6f f26
* f27 = usd_2025_mine; expected 37470.75
quietly summarize value if role == "c2025_mine"
scalar f27 = r(sum)
display "usd_2025_mine = " %20.6f f27
* f28 = usd_2025_natural; expected 918887109.09
quietly summarize value if role == "c2025_natural"
scalar f28 = r(sum)
display "usd_2025_natural = " %20.6f f28
* f29 = usd_2025_not; expected 33631341.12
quietly summarize value if role == "c2025_not"
scalar f29 = r(sum)
display "usd_2025_not = " %20.6f f29
* f30 = usd_2025_oil; expected 11157275666.44
quietly summarize value if role == "c2025_oil"
scalar f30 = r(sum)
display "usd_2025_oil = " %20.6f f30
* f31 = usd_2025_phosphate; expected 15625874.73
quietly summarize value if role == "c2025_phosphate"
scalar f31 = r(sum)
display "usd_2025_phosphate = " %20.6f f31
* f32 = usd_2025_potassium; expected 16568142.75
quietly summarize value if role == "c2025_potassium"
scalar f32 = r(sum)
display "usd_2025_potassium = " %20.6f f32
* f33 = usd_2025_quartz; expected 57.6
quietly summarize value if role == "c2025_quartz"
scalar f33 = r(sum)
display "usd_2025_quartz = " %20.6f f33
* f34 = usd_2025_soda; expected 20616449.93
quietly summarize value if role == "c2025_soda"
scalar f34 = r(sum)
display "usd_2025_soda = " %20.6f f34
* f35 = usd_2025_sodium; expected 12298918.9
quietly summarize value if role == "c2025_sodium"
scalar f35 = r(sum)
display "usd_2025_sodium = " %20.6f f35
* f36 = usd_2025_sulfur; expected 1011054.9299999999
quietly summarize value if role == "c2025_sulfur"
scalar f36 = r(sum)
display "usd_2025_sulfur = " %20.6f f36
* f37 = usd_2025_wind; expected 28572570.19
quietly summarize value if role == "c2025_wind"
scalar f37 = r(sum)
display "usd_2025_wind = " %20.6f f37
* f38 = usd_2025_zinc; expected 997416.38
quietly summarize value if role == "c2025_zinc"
scalar f38 = r(sum)
display "usd_2025_zinc = " %20.6f f38
* f39 = usd_2025_vs_2024; expected -6.5113201505852425
scalar f39 = (f2/f1-1)*100
display "usd_2025_vs_2024 = " %20.6f f39
* f40 = ytd_2026_vs_2025; expected 83.0060479255741
scalar f40 = (f4/f3-1)*100
display "ytd_2026_vs_2025 = " %20.6f f40
