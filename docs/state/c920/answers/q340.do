* Reprint the figures of question q340 of chain 920 from q340.csv (Stata; not run here).
* Has working from home narrowed the gap between weekdays and weekends on the grid since 2019?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q340.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wk_2019; expected 11224143.375478927
quietly summarize value if role == "wk2019"
scalar f1 = r(mean)
display "wk_2019 = " %20.6f f1
* f2 = we_2019; expected 10454803.721153846
quietly summarize value if role == "we2019"
scalar f2 = r(mean)
display "we_2019 = " %20.6f f2
* f3 = gap_2019; expected -6.854328464886117
scalar f3 = (f2/f1-1)*100
display "gap_2019 = " %20.6f f3
* f4 = wk_2020; expected 10830109.152671756
quietly summarize value if role == "wk2020"
scalar f4 = r(mean)
display "wk_2020 = " %20.6f f4
* f5 = we_2020; expected 10172651.442307692
quietly summarize value if role == "we2020"
scalar f5 = r(mean)
display "we_2020 = " %20.6f f5
* f6 = gap_2020; expected -6.070647129183104
scalar f6 = (f5/f4-1)*100
display "gap_2020 = " %20.6f f6
* f7 = wk_2021; expected 11187069.065134099
quietly summarize value if role == "wk2021"
scalar f7 = r(mean)
display "wk_2021 = " %20.6f f7
* f8 = we_2021; expected 10495391.788461538
quietly summarize value if role == "we2021"
scalar f8 = r(mean)
display "we_2021 = " %20.6f f8
* f9 = gap_2021; expected -6.1828283408767
scalar f9 = (f8/f7-1)*100
display "gap_2021 = " %20.6f f9
* f10 = wk_2022; expected 11527554.35
quietly summarize value if role == "wk2022"
scalar f10 = r(mean)
display "wk_2022 = " %20.6f f10
* f11 = we_2022; expected 10903172.123809524
quietly summarize value if role == "we2022"
scalar f11 = r(mean)
display "we_2022 = " %20.6f f11
* f12 = gap_2022; expected -5.416432724869136
scalar f12 = (f11/f10-1)*100
display "gap_2022 = " %20.6f f12
* f13 = wk_2023; expected 11363512.86923077
quietly summarize value if role == "wk2023"
scalar f13 = r(mean)
display "wk_2023 = " %20.6f f13
* f14 = we_2023; expected 10705550.514285713
quietly summarize value if role == "we2023"
scalar f14 = r(mean)
display "we_2023 = " %20.6f f14
* f15 = gap_2023; expected -5.790131647816721
scalar f15 = (f14/f13-1)*100
display "gap_2023 = " %20.6f f15
* f16 = wk_2024; expected 11629432.251908397
quietly summarize value if role == "wk2024"
scalar f16 = r(mean)
display "wk_2024 = " %20.6f f16
* f17 = we_2024; expected 11049103.028846154
quietly summarize value if role == "we2024"
scalar f17 = r(mean)
display "we_2024 = " %20.6f f17
* f18 = gap_2024; expected -4.990176738567875
scalar f18 = (f17/f16-1)*100
display "gap_2024 = " %20.6f f18
* f19 = wk_2025; expected 11973822.287356323
quietly summarize value if role == "wk2025"
scalar f19 = r(mean)
display "wk_2025 = " %20.6f f19
* f20 = we_2025; expected 11280196.057692308
quietly summarize value if role == "we2025"
scalar f20 = r(mean)
display "we_2025 = " %20.6f f20
* f21 = gap_2025; expected -5.79285555621153
scalar f21 = (f20/f19-1)*100
display "gap_2025 = " %20.6f f21
