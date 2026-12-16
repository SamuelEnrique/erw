* Reprint the figures of question q443 of chain 920 from q443.csv (Stata; not run here).
* Which country makes the largest share of its electricity from wind and sun together, and where is the US?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q443.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = tot_USA_2014; expected 4104796801.32
quietly summarize value if role == "tot_USA_2014"
assert r(N) == 1
scalar f1 = r(mean)
display "tot_USA_2014 = " %20.6f f1
* f2 = ws_USA_2014; expected 210578971.79000002
quietly summarize value if role == "ws_USA_2014"
scalar f2 = r(sum)
display "ws_USA_2014 = " %20.6f f2
* f3 = wind_USA_2014; expected 181655281.86
quietly summarize value if role == "wind_USA_2014"
scalar f3 = r(sum)
display "wind_USA_2014 = " %20.6f f3
* f4 = ws_share_USA_2014; expected 5.130070548736616
scalar f4 = f2/f1*100
display "ws_share_USA_2014 = " %20.6f f4
* f5 = wind_share_USA_2014; expected 4.425439081456705
scalar f5 = f3/f1*100
display "wind_share_USA_2014 = " %20.6f f5
* f6 = tot_USA_2024; expected 4392552346.23
quietly summarize value if role == "tot_USA_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "tot_USA_2024 = " %20.6f f6
* f7 = ws_USA_2024; expected 755656318.27
quietly summarize value if role == "ws_USA_2024"
scalar f7 = r(sum)
display "ws_USA_2024 = " %20.6f f7
* f8 = wind_USA_2024; expected 451904356.59
quietly summarize value if role == "wind_USA_2024"
scalar f8 = r(sum)
display "wind_USA_2024 = " %20.6f f8
* f9 = ws_share_USA_2024; expected 17.20312608041104
scalar f9 = f7/f6*100
display "ws_share_USA_2024 = " %20.6f f9
* f10 = wind_share_USA_2024; expected 10.287967472439034
scalar f10 = f8/f6*100
display "wind_share_USA_2024 = " %20.6f f10
* f11 = tot_CAN_2014; expected 646188000.0
quietly summarize value if role == "tot_CAN_2014"
assert r(N) == 1
scalar f11 = r(mean)
display "tot_CAN_2014 = " %20.6f f11
* f12 = ws_CAN_2014; expected 24414000.0
quietly summarize value if role == "ws_CAN_2014"
scalar f12 = r(sum)
display "ws_CAN_2014 = " %20.6f f12
* f13 = wind_CAN_2014; expected 22315000.0
quietly summarize value if role == "wind_CAN_2014"
scalar f13 = r(sum)
display "wind_CAN_2014 = " %20.6f f13
* f14 = ws_share_CAN_2014; expected 3.7781574402495868
scalar f14 = f12/f11*100
display "ws_share_CAN_2014 = " %20.6f f14
* f15 = wind_share_CAN_2014; expected 3.4533293716379756
scalar f15 = f13/f11*100
display "wind_share_CAN_2014 = " %20.6f f15
* f16 = tot_CAN_2024; expected 611344773.1999999
quietly summarize value if role == "tot_CAN_2024"
assert r(N) == 1
scalar f16 = r(mean)
display "tot_CAN_2024 = " %20.6f f16
* f17 = ws_CAN_2024; expected 54211773.2
quietly summarize value if role == "ws_CAN_2024"
scalar f17 = r(sum)
display "ws_CAN_2024 = " %20.6f f17
* f18 = wind_CAN_2024; expected 46361129.400000006
quietly summarize value if role == "wind_CAN_2024"
scalar f18 = r(sum)
display "wind_CAN_2024 = " %20.6f f18
* f19 = ws_share_CAN_2024; expected 8.86762684110898
scalar f19 = f17/f16*100
display "ws_share_CAN_2024 = " %20.6f f19
* f20 = wind_share_CAN_2024; expected 7.5834670438628375
scalar f20 = f18/f16*100
display "wind_share_CAN_2024 = " %20.6f f20
* f21 = tot_MEX_2014; expected 301582700.0
quietly summarize value if role == "tot_MEX_2014"
assert r(N) == 1
scalar f21 = r(mean)
display "tot_MEX_2014 = " %20.6f f21
* f22 = ws_MEX_2014; expected 6571700.0
quietly summarize value if role == "ws_MEX_2014"
scalar f22 = r(sum)
display "ws_MEX_2014 = " %20.6f f22
* f23 = wind_MEX_2014; expected 6351000.0
quietly summarize value if role == "wind_MEX_2014"
scalar f23 = r(sum)
display "wind_MEX_2014 = " %20.6f f23
* f24 = ws_share_MEX_2014; expected 2.1790706164511424
scalar f24 = f22/f21*100
display "ws_share_MEX_2014 = " %20.6f f24
* f25 = wind_share_MEX_2014; expected 2.1058900261851887
scalar f25 = f23/f21*100
display "wind_share_MEX_2014 = " %20.6f f25
* f26 = tot_MEX_2024; expected 386833963.495
quietly summarize value if role == "tot_MEX_2024"
assert r(N) == 1
scalar f26 = r(mean)
display "tot_MEX_2024 = " %20.6f f26
* f27 = ws_MEX_2024; expected 43704840.400000006
quietly summarize value if role == "ws_MEX_2024"
scalar f27 = r(sum)
display "ws_MEX_2024 = " %20.6f f27
* f28 = wind_MEX_2024; expected 19659217.1
quietly summarize value if role == "wind_MEX_2024"
scalar f28 = r(sum)
display "wind_MEX_2024 = " %20.6f f28
* f29 = ws_share_MEX_2024; expected 11.298087687319862
scalar f29 = f27/f26*100
display "ws_share_MEX_2024 = " %20.6f f29
* f30 = wind_share_MEX_2024; expected 5.082081449721026
scalar f30 = f28/f26*100
display "wind_share_MEX_2024 = " %20.6f f30
