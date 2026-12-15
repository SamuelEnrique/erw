* Reprint the figures of question q16 of chain 920 from q16.csv (Stata; not run here).
* Did the US make more electricity from the sun than from coal this year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q16.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_2015_solar; expected 19683767.53
quietly summarize value if role == "US_2015_solar"
scalar f1 = r(sum)
display "US_2015_solar = " %20.6f f1
* f2 = US_2015_coal; expected 1078917483.69
quietly summarize value if role == "US_2015_coal"
scalar f2 = r(sum)
display "US_2015_coal = " %20.6f f2
* f3 = US_2016_solar; expected 27672229.05
quietly summarize value if role == "US_2016_solar"
scalar f3 = r(sum)
display "US_2016_solar = " %20.6f f3
* f4 = US_2016_coal; expected 934267406.35
quietly summarize value if role == "US_2016_coal"
scalar f4 = r(sum)
display "US_2016_coal = " %20.6f f4
* f5 = US_2017_solar; expected 42393438.5
quietly summarize value if role == "US_2017_solar"
scalar f5 = r(sum)
display "US_2017_solar = " %20.6f f5
* f6 = US_2017_coal; expected 918528046.39
quietly summarize value if role == "US_2017_coal"
scalar f6 = r(sum)
display "US_2017_coal = " %20.6f f6
* f7 = US_2018_solar; expected 52003218.88
quietly summarize value if role == "US_2018_solar"
scalar f7 = r(sum)
display "US_2018_solar = " %20.6f f7
* f8 = US_2018_coal; expected 869086517.38
quietly summarize value if role == "US_2018_coal"
scalar f8 = r(sum)
display "US_2018_coal = " %20.6f f8
* f9 = US_2019_solar; expected 58026287.6
quietly summarize value if role == "US_2019_solar"
scalar f9 = r(sum)
display "US_2019_solar = " %20.6f f9
* f10 = US_2019_coal; expected 750049505.94
quietly summarize value if role == "US_2019_coal"
scalar f10 = r(sum)
display "US_2019_coal = " %20.6f f10
* f11 = US_2020_solar; expected 71255588.31
quietly summarize value if role == "US_2020_solar"
scalar f11 = r(sum)
display "US_2020_solar = " %20.6f f11
* f12 = US_2020_coal; expected 573818493.01
quietly summarize value if role == "US_2020_coal"
scalar f12 = r(sum)
display "US_2020_coal = " %20.6f f12
* f13 = US_2021_solar; expected 92104243.54
quietly summarize value if role == "US_2021_solar"
scalar f13 = r(sum)
display "US_2021_solar = " %20.6f f13
* f14 = US_2021_coal; expected 717975674.1
quietly summarize value if role == "US_2021_coal"
scalar f14 = r(sum)
display "US_2021_coal = " %20.6f f14
* f15 = US_2022_solar; expected 116670737.87
quietly summarize value if role == "US_2022_solar"
scalar f15 = r(sum)
display "US_2022_solar = " %20.6f f15
* f16 = US_2022_coal; expected 647525299.63
quietly summarize value if role == "US_2022_coal"
scalar f16 = r(sum)
display "US_2022_coal = " %20.6f f16
* f17 = US_2023_solar; expected 131851018.89999999
quietly summarize value if role == "US_2023_solar"
scalar f17 = r(sum)
display "US_2023_solar = " %20.6f f17
* f18 = US_2023_coal; expected 516608354.82
quietly summarize value if role == "US_2023_coal"
scalar f18 = r(sum)
display "US_2023_coal = " %20.6f f18
* f19 = US_2024_solar; expected 173563914.78
quietly summarize value if role == "US_2024_solar"
scalar f19 = r(sum)
display "US_2024_solar = " %20.6f f19
* f20 = US_2024_coal; expected 497541616.26
quietly summarize value if role == "US_2024_coal"
scalar f20 = r(sum)
display "US_2024_coal = " %20.6f f20
* f21 = US_2025_solar; expected 241315773.67
quietly summarize value if role == "US_2025_solar"
scalar f21 = r(sum)
display "US_2025_solar = " %20.6f f21
* f22 = US_2025_coal; expected 560330386.3199999
quietly summarize value if role == "US_2025_coal"
scalar f22 = r(sum)
display "US_2025_coal = " %20.6f f22
* f23 = US_2026_solar; expected 288377155.65999997
quietly summarize value if role == "US_2026_solar"
scalar f23 = r(sum)
display "US_2026_solar = " %20.6f f23
* f24 = US_2026_coal; expected 522893728.67
quietly summarize value if role == "US_2026_coal"
scalar f24 = r(sum)
display "US_2026_coal = " %20.6f f24
* f25 = US_2026_solar_over_coal; expected 0.5515024178880442
scalar f25 = f23/f24
display "US_2026_solar_over_coal = " %20.6f f25
* f26 = TX_2015_solar; expected 296925.77999999997
quietly summarize value if role == "TX_2015_solar"
scalar f26 = r(sum)
display "TX_2015_solar = " %20.6f f26
* f27 = TX_2015_coal; expected 96297720.68
quietly summarize value if role == "TX_2015_coal"
scalar f27 = r(sum)
display "TX_2015_coal = " %20.6f f27
* f28 = TX_2016_solar; expected 522106.80000000005
quietly summarize value if role == "TX_2016_solar"
scalar f28 = r(sum)
display "TX_2016_solar = " %20.6f f28
* f29 = TX_2016_coal; expected 87461971.15
quietly summarize value if role == "TX_2016_coal"
scalar f29 = r(sum)
display "TX_2016_coal = " %20.6f f29
* f30 = TX_2017_solar; expected 1689222.98
quietly summarize value if role == "TX_2017_solar"
scalar f30 = r(sum)
display "TX_2017_solar = " %20.6f f30
* f31 = TX_2017_coal; expected 101714294.17
quietly summarize value if role == "TX_2017_coal"
scalar f31 = r(sum)
display "TX_2017_coal = " %20.6f f31
* f32 = TX_2018_solar; expected 2562099.69
quietly summarize value if role == "TX_2018_solar"
scalar f32 = r(sum)
display "TX_2018_solar = " %20.6f f32
* f33 = TX_2018_coal; expected 83676410.81
quietly summarize value if role == "TX_2018_coal"
scalar f33 = r(sum)
display "TX_2018_coal = " %20.6f f33
* f34 = TX_2019_solar; expected 3421519.46
quietly summarize value if role == "TX_2019_solar"
scalar f34 = r(sum)
display "TX_2019_solar = " %20.6f f34
* f35 = TX_2019_coal; expected 71750403.52
quietly summarize value if role == "TX_2019_coal"
scalar f35 = r(sum)
display "TX_2019_coal = " %20.6f f35
* f36 = TX_2020_solar; expected 6629911.33
quietly summarize value if role == "TX_2020_solar"
scalar f36 = r(sum)
display "TX_2020_solar = " %20.6f f36
* f37 = TX_2020_coal; expected 57848055.76
quietly summarize value if role == "TX_2020_coal"
scalar f37 = r(sum)
display "TX_2020_coal = " %20.6f f37
* f38 = TX_2021_solar; expected 11290053.85
quietly summarize value if role == "TX_2021_solar"
scalar f38 = r(sum)
display "TX_2021_solar = " %20.6f f38
* f39 = TX_2021_coal; expected 69340353.57000001
quietly summarize value if role == "TX_2021_coal"
scalar f39 = r(sum)
display "TX_2021_coal = " %20.6f f39
* f40 = TX_2022_solar; expected 18170585.62
quietly summarize value if role == "TX_2022_solar"
scalar f40 = r(sum)
display "TX_2022_solar = " %20.6f f40
* f41 = TX_2022_coal; expected 66411298.55
quietly summarize value if role == "TX_2022_coal"
scalar f41 = r(sum)
display "TX_2022_coal = " %20.6f f41
* f42 = TX_2023_solar; expected 22205846.69
quietly summarize value if role == "TX_2023_solar"
scalar f42 = r(sum)
display "TX_2023_solar = " %20.6f f42
* f43 = TX_2023_coal; expected 55005676.01
quietly summarize value if role == "TX_2023_coal"
scalar f43 = r(sum)
display "TX_2023_coal = " %20.6f f43
* f44 = TX_2024_solar; expected 30858404.13
quietly summarize value if role == "TX_2024_solar"
scalar f44 = r(sum)
display "TX_2024_solar = " %20.6f f44
* f45 = TX_2024_coal; expected 48838131.72
quietly summarize value if role == "TX_2024_coal"
scalar f45 = r(sum)
display "TX_2024_coal = " %20.6f f45
* f46 = TX_2025_solar; expected 51385738.78
quietly summarize value if role == "TX_2025_solar"
scalar f46 = r(sum)
display "TX_2025_solar = " %20.6f f46
* f47 = TX_2025_coal; expected 52513570.07
quietly summarize value if role == "TX_2025_coal"
scalar f47 = r(sum)
display "TX_2025_coal = " %20.6f f47
* f48 = TX_2026_solar; expected 64844653.83
quietly summarize value if role == "TX_2026_solar"
scalar f48 = r(sum)
display "TX_2026_solar = " %20.6f f48
* f49 = TX_2026_coal; expected 50219721.67
quietly summarize value if role == "TX_2026_coal"
scalar f49 = r(sum)
display "TX_2026_coal = " %20.6f f49
* f50 = TX_2026_solar_over_coal; expected 1.2912189011341448
scalar f50 = f48/f49
display "TX_2026_solar_over_coal = " %20.6f f50
