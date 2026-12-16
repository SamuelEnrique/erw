* Reprint the figures of question q401 of chain 920 from q401.csv (Stata; not run here).
* How full is Lake Powell going into this winter, against a year ago and against its fullest?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q401.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = af_913_newest; expected 139818.46
quietly summarize value if role == "n913"
assert r(N) == 1
scalar f1 = r(mean)
display "af_913_newest = " %20.6f f1
* f2 = af_913_year_before; expected 396160.01
quietly summarize value if role == "y913"
assert r(N) == 1
scalar f2 = r(mean)
display "af_913_year_before = " %20.6f f2
* f3 = af_913_max; expected 831720.813
quietly summarize value if role == "m913"
assert r(N) == 1
scalar f3 = r(mean)
display "af_913_max = " %20.6f f3
* f4 = change_913; expected -64.7065689442001
scalar f4 = (f1/f2-1)*100
display "change_913 = " %20.6f f4
* f5 = of_max_913; expected 16.81074440059732
scalar f5 = f1/f3*100
display "of_max_913 = " %20.6f f5
* f6 = af_914_newest; expected 109246.04
quietly summarize value if role == "n914"
assert r(N) == 1
scalar f6 = r(mean)
display "af_914_newest = " %20.6f f6
* f7 = af_914_year_before; expected 112357.8
quietly summarize value if role == "y914"
assert r(N) == 1
scalar f7 = r(mean)
display "af_914_year_before = " %20.6f f7
* f8 = af_914_max; expected 120132.031
quietly summarize value if role == "m914"
assert r(N) == 1
scalar f8 = r(mean)
display "af_914_max = " %20.6f f8
* f9 = change_914; expected -2.7695095489587818
scalar f9 = (f6/f7-1)*100
display "change_914 = " %20.6f f9
* f10 = of_max_914; expected 90.9383110321343
scalar f10 = f6/f8*100
display "of_max_914 = " %20.6f f10
* f11 = af_915_newest; expected 15767.97
quietly summarize value if role == "n915"
assert r(N) == 1
scalar f11 = r(mean)
display "af_915_newest = " %20.6f f11
* f12 = af_915_year_before; expected 16492.25
quietly summarize value if role == "y915"
assert r(N) == 1
scalar f12 = r(mean)
display "af_915_year_before = " %20.6f f12
* f13 = af_915_max; expected 20097.0
quietly summarize value if role == "m915"
assert r(N) == 1
scalar f13 = r(mean)
display "af_915_max = " %20.6f f13
* f14 = change_915; expected -4.391638496869743
scalar f14 = (f11/f12-1)*100
display "change_915 = " %20.6f f14
* f15 = of_max_915; expected 78.45932228690849
scalar f15 = f11/f13*100
display "of_max_915 = " %20.6f f15
* f16 = af_917_newest; expected 2441796.7
quietly summarize value if role == "n917"
assert r(N) == 1
scalar f16 = r(mean)
display "af_917_newest = " %20.6f f16
* f17 = af_917_year_before; expected 2994774.87
quietly summarize value if role == "y917"
assert r(N) == 1
scalar f17 = r(mean)
display "af_917_year_before = " %20.6f f17
* f18 = af_917_max; expected 3913631.0
quietly summarize value if role == "m917"
assert r(N) == 1
scalar f18 = r(mean)
display "af_917_max = " %20.6f f18
* f19 = change_917; expected -18.464765934141813
scalar f19 = (f16/f17-1)*100
display "change_917 = " %20.6f f19
* f20 = of_max_917; expected 62.39210339452034
scalar f20 = f16/f18*100
display "of_max_917 = " %20.6f f20
