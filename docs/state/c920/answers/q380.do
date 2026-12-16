* Reprint the figures of question q380 of chain 920 from q380.csv (Stata; not run here).
* How much of Germany's electricity came from wind and sun in 2026, against the US?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q380.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = de_2015; expected 368218973.43
quietly summarize value if role == "de2015"
scalar f1 = r(sum)
display "de_2015 = " %20.6f f1
* f2 = de_ws_2015; expected 83559741.07
quietly summarize value if role == "dews2015"
scalar f2 = r(sum)
display "de_ws_2015 = " %20.6f f2
* f3 = de_share_2015; expected 22.69294824534213
scalar f3 = f2/f1*100
display "de_share_2015 = " %20.6f f3
* f4 = us_2015; expected 3152233386.27
quietly summarize value if role == "us2015"
scalar f4 = r(sum)
display "us_2015 = " %20.6f f4
* f5 = us_ws_2015; expected 165287735.81
quietly summarize value if role == "usws2015"
scalar f5 = r(sum)
display "us_ws_2015 = " %20.6f f5
* f6 = us_share_2015; expected 5.243511997872181
scalar f6 = f5/f4*100
display "us_share_2015 = " %20.6f f6
* f7 = de_2025; expected 320333481.76
quietly summarize value if role == "de2025"
scalar f7 = r(sum)
display "de_2025 = " %20.6f f7
* f8 = de_ws_2025; expected 154218425.98
quietly summarize value if role == "dews2025"
scalar f8 = r(sum)
display "de_ws_2025 = " %20.6f f8
* f9 = de_share_2025; expected 48.14308673969442
scalar f9 = f8/f7*100
display "de_share_2025 = " %20.6f f9
* f10 = us_2025; expected 3444883234.15
quietly summarize value if role == "us2025"
scalar f10 = r(sum)
display "us_2025 = " %20.6f f10
* f11 = us_ws_2025; expected 650742361.79
quietly summarize value if role == "usws2025"
scalar f11 = r(sum)
display "us_ws_2025 = " %20.6f f11
* f12 = us_share_2025; expected 18.89011375883589
scalar f12 = f11/f10*100
display "us_share_2025 = " %20.6f f12
* f13 = de_2026; expected 342439873.32
quietly summarize value if role == "de2026"
scalar f13 = r(sum)
display "de_2026 = " %20.6f f13
* f14 = de_ws_2026; expected 174840758.41
quietly summarize value if role == "dews2026"
scalar f14 = r(sum)
display "de_ws_2026 = " %20.6f f14
* f15 = de_share_2026; expected 51.05735985558447
scalar f15 = f14/f13*100
display "de_share_2026 = " %20.6f f15
* f16 = us_2026; expected 3551074042.75
quietly summarize value if role == "us2026"
scalar f16 = r(sum)
display "us_2026 = " %20.6f f16
* f17 = us_ws_2026; expected 738442666.21
quietly summarize value if role == "usws2026"
scalar f17 = r(sum)
display "us_ws_2026 = " %20.6f f17
* f18 = us_share_2026; expected 20.794910422035016
scalar f18 = f17/f16*100
display "us_share_2026 = " %20.6f f18
