* Reprint the figures of question q558 of chain 920 from q558.csv (Stata; not run here).
* How many renewable fuel credits were made last year, and for which fuels?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q558.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = rins_2025; expected 23371569525.0
quietly summarize value if role == "r2025"
scalar f1 = r(sum)
display "rins_2025 = " %20.6f f1
* f2 = rins_d3_2025; expected 1290976604.0
quietly summarize value if role == "d3_2025"
scalar f2 = r(sum)
display "rins_d3_2025 = " %20.6f f2
* f3 = share_d3_2025; expected 5.523705212091442
scalar f3 = f2/f1*100
display "share_d3_2025 = " %20.6f f3
* f4 = rins_d4_2025; expected 7134715314.0
quietly summarize value if role == "d4_2025"
scalar f4 = r(sum)
display "rins_d4_2025 = " %20.6f f4
* f5 = share_d4_2025; expected 30.52732640128498
scalar f5 = f4/f1*100
display "share_d4_2025 = " %20.6f f5
* f6 = rins_d5_2025; expected 279164572.0
quietly summarize value if role == "d5_2025"
scalar f6 = r(sum)
display "rins_d5_2025 = " %20.6f f6
* f7 = share_d5_2025; expected 1.1944622362712287
scalar f7 = f6/f1*100
display "share_d5_2025 = " %20.6f f7
* f8 = rins_d6_2025; expected 14666476245.0
quietly summarize value if role == "d6_2025"
scalar f8 = r(sum)
display "rins_d6_2025 = " %20.6f f8
* f9 = share_d6_2025; expected 62.753492996316005
scalar f9 = f8/f1*100
display "share_d6_2025 = " %20.6f f9
* f10 = rins_d7_2025; expected 236790.0
quietly summarize value if role == "d7_2025"
scalar f10 = r(sum)
display "rins_d7_2025 = " %20.6f f10
* f11 = share_d7_2025; expected 0.0010131540363462175
scalar f11 = f10/f1*100
display "share_d7_2025 = " %20.6f f11
* f12 = rins_2020; expected 18318285501.0
quietly summarize value if role == "r2020"
scalar f12 = r(sum)
display "rins_2020 = " %20.6f f12
* f13 = rins_d3_2020; expected 505872211.0
quietly summarize value if role == "d3_2020"
scalar f13 = r(sum)
display "rins_d3_2020 = " %20.6f f13
* f14 = share_d3_2020; expected 2.761569640195772
scalar f14 = f13/f12*100
display "share_d3_2020 = " %20.6f f14
* f15 = rins_d4_2020; expected 4490241528.0
quietly summarize value if role == "d4_2020"
scalar f15 = r(sum)
display "rins_d4_2020 = " %20.6f f15
* f16 = share_d4_2020; expected 24.51234602580507
scalar f16 = f15/f12*100
display "share_d4_2020 = " %20.6f f16
* f17 = rins_d5_2020; expected 335236581.0
quietly summarize value if role == "d5_2020"
scalar f17 = r(sum)
display "rins_d5_2020 = " %20.6f f17
* f18 = share_d5_2020; expected 1.830065269927687
scalar f18 = f17/f12*100
display "share_d5_2020 = " %20.6f f18
* f19 = rins_d6_2020; expected 12986879289.0
quietly summarize value if role == "d6_2020"
scalar f19 = r(sum)
display "rins_d6_2020 = " %20.6f f19
* f20 = share_d6_2020; expected 70.8957139481806
scalar f20 = f19/f12*100
display "share_d6_2020 = " %20.6f f20
* f21 = rins_d7_2020; expected 55892.0
quietly summarize value if role == "d7_2020"
scalar f21 = r(sum)
display "rins_d7_2020 = " %20.6f f21
* f22 = share_d7_2020; expected 0.0003051158908782639
scalar f22 = f21/f12*100
display "share_d7_2020 = " %20.6f f22
* f23 = change_pct; expected 27.586009748151042
scalar f23 = (f1/f12-1)*100
display "change_pct = " %20.6f f23
