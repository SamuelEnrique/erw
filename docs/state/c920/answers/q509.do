* Reprint the figures of question q509 of chain 920 from q509.csv (Stata; not run here).
* How much of the Netherlands' electricity comes from wind and sun now, against five years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q509.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wind_2026_jj; expected 18048000.0
quietly summarize value if role == "wind_2026_jj"
scalar f1 = r(sum)
display "wind_2026_jj = " %20.6f f1
* f2 = solar_2026_jj; expected 18772000.0
quietly summarize value if role == "solar_2026_jj"
scalar f2 = r(sum)
display "solar_2026_jj = " %20.6f f2
* f3 = tot_2026_jj; expected 79491000.0
quietly summarize value if role == "tot_2026_jj"
scalar f3 = r(sum)
display "tot_2026_jj = " %20.6f f3
* f4 = gas_2026_jj; expected 27422000.0
quietly summarize value if role == "gas_2026_jj"
scalar f4 = r(sum)
display "gas_2026_jj = " %20.6f f4
* f5 = months_2026_jj; expected 7.0
quietly summarize value if role == "tot_2026_jj"
scalar f5 = r(N)
display "months_2026_jj = " %20.6f f5
* f6 = wind_share_pct_2026_jj; expected 22.70445710835189
scalar f6 = f1/f3*100
display "wind_share_pct_2026_jj = " %20.6f f6
* f7 = solar_share_pct_2026_jj; expected 23.615252041111574
scalar f7 = f2/f3*100
display "solar_share_pct_2026_jj = " %20.6f f7
* f8 = gas_share_pct_2026_jj; expected 34.496987080298396
scalar f8 = f4/f3*100
display "gas_share_pct_2026_jj = " %20.6f f8
* f9 = wind_2021_jj; expected 9550000.0
quietly summarize value if role == "wind_2021_jj"
scalar f9 = r(sum)
display "wind_2021_jj = " %20.6f f9
* f10 = solar_2021_jj; expected 7669000.0
quietly summarize value if role == "solar_2021_jj"
scalar f10 = r(sum)
display "solar_2021_jj = " %20.6f f10
* f11 = tot_2021_jj; expected 69780000.0
quietly summarize value if role == "tot_2021_jj"
scalar f11 = r(sum)
display "tot_2021_jj = " %20.6f f11
* f12 = gas_2021_jj; expected 35702000.0
quietly summarize value if role == "gas_2021_jj"
scalar f12 = r(sum)
display "gas_2021_jj = " %20.6f f12
* f13 = months_2021_jj; expected 7.0
quietly summarize value if role == "tot_2021_jj"
scalar f13 = r(N)
display "months_2021_jj = " %20.6f f13
* f14 = wind_share_pct_2021_jj; expected 13.685869876755518
scalar f14 = f9/f11*100
display "wind_share_pct_2021_jj = " %20.6f f14
* f15 = solar_share_pct_2021_jj; expected 10.990255087417598
scalar f15 = f10/f11*100
display "solar_share_pct_2021_jj = " %20.6f f15
* f16 = gas_share_pct_2021_jj; expected 51.16365720836916
scalar f16 = f12/f11*100
display "gas_share_pct_2021_jj = " %20.6f f16
* f17 = wind_2025_year; expected 32037000.0
quietly summarize value if role == "wind_2025_year"
scalar f17 = r(sum)
display "wind_2025_year = " %20.6f f17
* f18 = solar_2025_year; expected 25880000.0
quietly summarize value if role == "solar_2025_year"
scalar f18 = r(sum)
display "solar_2025_year = " %20.6f f18
* f19 = tot_2025_year; expected 131543000.0
quietly summarize value if role == "tot_2025_year"
scalar f19 = r(sum)
display "tot_2025_year = " %20.6f f19
* f20 = gas_2025_year; expected 47932000.0
quietly summarize value if role == "gas_2025_year"
scalar f20 = r(sum)
display "gas_2025_year = " %20.6f f20
* f21 = months_2025_year; expected 12.0
quietly summarize value if role == "tot_2025_year"
scalar f21 = r(N)
display "months_2025_year = " %20.6f f21
* f22 = wind_share_pct_2025_year; expected 24.35477372418145
scalar f22 = f17/f19*100
display "wind_share_pct_2025_year = " %20.6f f22
* f23 = solar_share_pct_2025_year; expected 19.674174984605795
scalar f23 = f18/f19*100
display "solar_share_pct_2025_year = " %20.6f f23
* f24 = gas_share_pct_2025_year; expected 36.43827493671271
scalar f24 = f20/f19*100
display "gas_share_pct_2025_year = " %20.6f f24
* f25 = wind_2020_year; expected 15278000.0
quietly summarize value if role == "wind_2020_year"
scalar f25 = r(sum)
display "wind_2020_year = " %20.6f f25
* f26 = solar_2020_year; expected 8566000.0
quietly summarize value if role == "solar_2020_year"
scalar f26 = r(sum)
display "solar_2020_year = " %20.6f f26
* f27 = tot_2020_year; expected 119838000.0
quietly summarize value if role == "tot_2020_year"
scalar f27 = r(sum)
display "tot_2020_year = " %20.6f f27
* f28 = gas_2020_year; expected 71197000.0
quietly summarize value if role == "gas_2020_year"
scalar f28 = r(sum)
display "gas_2020_year = " %20.6f f28
* f29 = months_2020_year; expected 12.0
quietly summarize value if role == "tot_2020_year"
scalar f29 = r(N)
display "months_2020_year = " %20.6f f29
* f30 = wind_share_pct_2020_year; expected 12.748877651496187
scalar f30 = f25/f27*100
display "wind_share_pct_2020_year = " %20.6f f30
* f31 = solar_share_pct_2020_year; expected 7.147983110532552
scalar f31 = f26/f27*100
display "solar_share_pct_2020_year = " %20.6f f31
* f32 = gas_share_pct_2020_year; expected 59.41103823495052
scalar f32 = f28/f27*100
display "gas_share_pct_2020_year = " %20.6f f32
