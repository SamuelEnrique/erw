* Reprint the figures of question q336 of chain 920 from q336.csv (Stata; not run here).
* Whose electricity use has grown most since 2015: the US, China or India?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q336.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = USA_2015; expected 3914299175.67
quietly summarize value if role == "USA_2015"
assert r(N) == 1
scalar f1 = r(mean)
display "USA_2015 = " %20.6f f1
* f2 = USA_2024; expected 4194340401.23
quietly summarize value if role == "USA_2024"
assert r(N) == 1
scalar f2 = r(mean)
display "USA_2024 = " %20.6f f2
* f3 = grow_USA; expected 280041225.55999994
scalar f3 = f2-f1
display "grow_USA = " %20.6f f3
* f4 = pct_USA; expected 7.1543132753021155
scalar f4 = (f2/f1-1)*100
display "pct_USA = " %20.6f f4
* f5 = CHN_2015; expected 5509539800.0
quietly summarize value if role == "CHN_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "CHN_2015 = " %20.6f f5
* f6 = CHN_2024; expected 9793703016.900002
quietly summarize value if role == "CHN_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "CHN_2024 = " %20.6f f6
* f7 = grow_CHN; expected 4284163216.9000015
scalar f7 = f6-f5
display "grow_CHN = " %20.6f f7
* f8 = pct_CHN; expected 77.75900297335181
scalar f8 = (f6/f5-1)*100
display "pct_CHN = " %20.6f f8
* f9 = IND_2015; expected 1111964200.0
quietly summarize value if role == "IND_2015"
assert r(N) == 1
scalar f9 = r(mean)
display "IND_2015 = " %20.6f f9
* f10 = IND_2024; expected 1757566374.7819998
quietly summarize value if role == "IND_2024"
assert r(N) == 1
scalar f10 = r(mean)
display "IND_2024 = " %20.6f f10
* f11 = grow_IND; expected 645602174.7819998
scalar f11 = f10-f9
display "grow_IND = " %20.6f f11
* f12 = pct_IND; expected 58.05961871632197
scalar f12 = (f10/f9-1)*100
display "pct_IND = " %20.6f f12
* f13 = chn_grow_over_usa; expected 15.298330480924504
scalar f13 = f7/f3
display "chn_grow_over_usa = " %20.6f f13
* f14 = ind_grow_over_usa; expected 2.3053826217585844
scalar f14 = f11/f3
display "ind_grow_over_usa = " %20.6f f14
