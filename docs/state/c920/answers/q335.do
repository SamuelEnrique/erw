* Reprint the figures of question q335 of chain 920 from q335.csv (Stata; not run here).
* Does the US burn more oil than any other country, and how close is China?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q335.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = USA_2005; expected 20802.16112328767
quietly summarize value if role == "USA_2005"
assert r(N) == 1
scalar f1 = r(mean)
display "USA_2005 = " %20.6f f1
* f2 = USA_2015; expected 19531.631558904108
quietly summarize value if role == "USA_2015"
assert r(N) == 1
scalar f2 = r(mean)
display "USA_2015 = " %20.6f f2
* f3 = USA_2024; expected 20463.72024590164
quietly summarize value if role == "USA_2024"
assert r(N) == 1
scalar f3 = r(mean)
display "USA_2024 = " %20.6f f3
* f4 = CHN_2005; expected 6970.258
quietly summarize value if role == "CHN_2005"
assert r(N) == 1
scalar f4 = r(mean)
display "CHN_2005 = " %20.6f f4
* f5 = CHN_2015; expected 11958.034531013698
quietly summarize value if role == "CHN_2015"
assert r(N) == 1
scalar f5 = r(mean)
display "CHN_2015 = " %20.6f f5
* f6 = CHN_2024; expected 16370.53619973
quietly summarize value if role == "CHN_2024"
assert r(N) == 1
scalar f6 = r(mean)
display "CHN_2024 = " %20.6f f6
* f7 = usa_over_chn_2005; expected 2.9844176676512792
scalar f7 = f1/f4
display "usa_over_chn_2005 = " %20.6f f7
* f8 = usa_over_chn_2015; expected 1.633347981078993
scalar f8 = f2/f5
display "usa_over_chn_2015 = " %20.6f f8
* f9 = usa_over_chn_2024; expected 1.2500335967150025
scalar f9 = f3/f6
display "usa_over_chn_2024 = " %20.6f f9
* f10 = top; expected 20463.72024590164
quietly summarize value if role == "all"
scalar f10 = r(max)
display "top = " %20.6f f10
* f11 = top_at; expected USA
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f11) clean
display "top_at = `f11'"
* f12 = world_countries; expected 103063.87758496134
quietly summarize value if role == "all"
scalar f12 = r(sum)
display "world_countries = " %20.6f f12
* f13 = usa_share; expected 19.855375836245095
scalar f13 = f3/f12*100
display "usa_share = " %20.6f f13
