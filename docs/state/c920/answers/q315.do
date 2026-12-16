* Reprint the figures of question q315 of chain 920 from q315.csv (Stata; not run here).
* Does the US produce more natural gas than any other country, and how much more than Russia?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q315.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usa_2024; expected 37766.605374
quietly summarize value if role == "g_USA_2024"
assert r(N) == 1
scalar f1 = r(mean)
display "usa_2024 = " %20.6f f1
* f2 = rus_2024; expected 22673.46303
quietly summarize value if role == "g_RUS_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "rus_2024 = " %20.6f f2
* f3 = world_2024; expected 148969.595737064
quietly summarize value if role == "w_2024"
assert r(N) == 1
scalar f3 = r(mean)
display "world_2024 = " %20.6f f3
* f4 = usa_over_rus_2024; expected 1.6656743314433164
scalar f4 = f1/f2
display "usa_over_rus_2024 = " %20.6f f4
* f5 = usa_share_2024; expected 25.351888207214607
scalar f5 = f1/f3*100
display "usa_share_2024 = " %20.6f f5
* f6 = rus_share_2024; expected 15.22019504571884
scalar f6 = f2/f3*100
display "rus_share_2024 = " %20.6f f6
* f7 = usa_2005; expected 18050.597772
quietly summarize value if role == "g_USA_2005"
assert r(N) == 1
scalar f7 = r(mean)
display "usa_2005 = " %20.6f f7
* f8 = rus_2005; expected 21224.315
quietly summarize value if role == "g_RUS_2005"
assert r(N) == 1
scalar f8 = r(mean)
display "rus_2005 = " %20.6f f8
* f9 = world_2005; expected 98597.53985191938
quietly summarize value if role == "w_2005"
assert r(N) == 1
scalar f9 = r(mean)
display "world_2005 = " %20.6f f9
* f10 = usa_over_rus_2005; expected 0.8504678606588718
scalar f10 = f7/f8
display "usa_over_rus_2005 = " %20.6f f10
* f11 = usa_share_2005; expected 18.307351074996028
scalar f11 = f7/f9*100
display "usa_share_2005 = " %20.6f f11
* f12 = rus_share_2005; expected 21.526211538214994
scalar f12 = f8/f9*100
display "rus_share_2005 = " %20.6f f12
