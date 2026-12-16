* Reprint the figures of question q540 of chain 920 from q540.csv (Stata; not run here).
* Which American industry uses the most energy?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q540.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = sum_3digit_tbtu; expected 15740.0
quietly summarize value if role == "three"
scalar f1 = r(sum)
display "sum_3digit_tbtu = " %20.6f f1
* f2 = top_tbtu; expected 3976.0
quietly summarize value if role == "three"
scalar f2 = r(max)
display "top_tbtu = " %20.6f f2
* f3 = top_code; expected 325
quietly summarize value if role == "three"
levelsof label if role == "three" & value == r(max), local(f3) clean
display "top_code = `f3'"
* f4 = all_manufacturing_tbtu; expected 15742.0
quietly summarize value if role == "all"
assert r(N) == 1
scalar f4 = r(mean)
display "all_manufacturing_tbtu = " %20.6f f4
* f5 = top_share_pct; expected 25.260482846251588
scalar f5 = f2/f1*100
display "top_share_pct = " %20.6f f5
* f6 = top_share_of_all_pct; expected 25.257273535764195
scalar f6 = f2/f4*100
display "top_share_of_all_pct = " %20.6f f6
* f7 = tbtu_324; expected 3543.0
quietly summarize value if role == "n324"
assert r(N) == 1
scalar f7 = r(mean)
display "tbtu_324 = " %20.6f f7
* f8 = tbtu_325; expected 3976.0
quietly summarize value if role == "n325"
assert r(N) == 1
scalar f8 = r(mean)
display "tbtu_325 = " %20.6f f8
* f9 = tbtu_322; expected 2003.0
quietly summarize value if role == "n322"
assert r(N) == 1
scalar f9 = r(mean)
display "tbtu_322 = " %20.6f f9
* f10 = tbtu_331; expected 1449.0
quietly summarize value if role == "n331"
assert r(N) == 1
scalar f10 = r(mean)
display "tbtu_331 = " %20.6f f10
* f11 = tbtu_311; expected 1235.0
quietly summarize value if role == "n311"
assert r(N) == 1
scalar f11 = r(mean)
display "tbtu_311 = " %20.6f f11
* f12 = share_of_all_pct_324; expected 22.506670054630924
scalar f12 = f7/f4*100
display "share_of_all_pct_324 = " %20.6f f12
* f13 = share_of_all_pct_331; expected 9.204675390674629
scalar f13 = f10/f4*100
display "share_of_all_pct_331 = " %20.6f f13
