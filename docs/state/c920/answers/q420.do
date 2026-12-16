* Reprint the figures of question q420 of chain 920 from q420.csv (Stata; not run here).
* Do Americans put out more CO2 for each person than people in Europe, China and India?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q420.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = t_USA_2024; expected 4782270920.0
quietly summarize value if role == "USA2024"
assert r(N) == 1
scalar f1 = r(mean)
display "t_USA_2024 = " %20.6f f1
* f2 = t_USA_2005; expected 6007148548.0
quietly summarize value if role == "USA2005"
assert r(N) == 1
scalar f2 = r(mean)
display "t_USA_2005 = " %20.6f f2
* f3 = change_USA_2005_2024; expected -20.390333586936293
scalar f3 = (f1/f2-1)*100
display "change_USA_2005_2024 = " %20.6f f3
* f4 = t_CHN_2024; expected 12715943177.949
quietly summarize value if role == "CHN2024"
assert r(N) == 1
scalar f4 = r(mean)
display "t_CHN_2024 = " %20.6f f4
* f5 = t_CHN_2005; expected 6120077564.125999
quietly summarize value if role == "CHN2005"
assert r(N) == 1
scalar f5 = r(mean)
display "t_CHN_2005 = " %20.6f f5
* f6 = change_CHN_2005_2024; expected 107.77421600807679
scalar f6 = (f4/f5-1)*100
display "change_CHN_2005_2024 = " %20.6f f6
* f7 = t_IND_2024; expected 2871775026.006
quietly summarize value if role == "IND2024"
assert r(N) == 1
scalar f7 = r(mean)
display "t_IND_2024 = " %20.6f f7
* f8 = t_IND_2005; expected 1118583113.079
quietly summarize value if role == "IND2005"
assert r(N) == 1
scalar f8 = r(mean)
display "t_IND_2005 = " %20.6f f8
* f9 = change_IND_2005_2024; expected 156.73327197843912
scalar f9 = (f7/f8-1)*100
display "change_IND_2005_2024 = " %20.6f f9
* f10 = t_EU27_2024; expected 2567724066.943
quietly summarize value if role == "EU272024"
assert r(N) == 1
scalar f10 = r(mean)
display "t_EU27_2024 = " %20.6f f10
* f11 = t_EU27_2005; expected 3718708981.045
quietly summarize value if role == "EU272005"
assert r(N) == 1
scalar f11 = r(mean)
display "t_EU27_2005 = " %20.6f f11
* f12 = change_EU27_2005_2024; expected -30.951196234198463
scalar f12 = (f10/f11-1)*100
display "change_EU27_2005_2024 = " %20.6f f12
* f13 = t_WORL_2024; expected 37928008921.28
quietly summarize value if role == "WORL2024"
assert r(N) == 1
scalar f13 = r(mean)
display "t_WORL_2024 = " %20.6f f13
* f14 = t_WORL_2005; expected 28700966697.098
quietly summarize value if role == "WORL2005"
assert r(N) == 1
scalar f14 = r(mean)
display "t_WORL_2005 = " %20.6f f14
* f15 = change_WORL_2005_2024; expected 32.14889004109733
scalar f15 = (f13/f14-1)*100
display "change_WORL_2005_2024 = " %20.6f f15
* f16 = us_share_2024; expected 12.608810892039326
scalar f16 = f1/f13*100
display "us_share_2024 = " %20.6f f16
* f17 = china_over_us_2024; expected 2.6589759113749665
scalar f17 = f4/f1
display "china_over_us_2024 = " %20.6f f17
