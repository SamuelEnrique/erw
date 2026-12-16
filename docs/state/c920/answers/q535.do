* Reprint the figures of question q535 of chain 920 from q535.csv (Stata; not run here).
* How much of America's proved natural gas reserves is shale gas, against ten years ago?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q535.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = shale_bcf_2021; expected 393779.0
quietly summarize value if role == "sh2021"
assert r(N) == 1
scalar f1 = r(mean)
display "shale_bcf_2021 = " %20.6f f1
* f2 = shale_bcf_2011; expected 131616.0
quietly summarize value if role == "sh2011"
assert r(N) == 1
scalar f2 = r(mean)
display "shale_bcf_2011 = " %20.6f f2
* f3 = shale_bcf_2007; expected 23304.0
quietly summarize value if role == "sh2007"
assert r(N) == 1
scalar f3 = r(mean)
display "shale_bcf_2007 = " %20.6f f3
* f4 = total_bcf_2021; expected 589236.0
quietly summarize value if role == "t2021"
assert r(N) == 1
scalar f4 = r(mean)
display "total_bcf_2021 = " %20.6f f4
* f5 = shale_share_pct_2021; expected 66.82874094590284
scalar f5 = f1/f4*100
display "shale_share_pct_2021 = " %20.6f f5
* f6 = total_bcf_2011; expected 334067.0
quietly summarize value if role == "t2011"
assert r(N) == 1
scalar f6 = r(mean)
display "total_bcf_2011 = " %20.6f f6
* f7 = shale_share_pct_2011; expected 39.398084815321475
scalar f7 = f2/f6*100
display "shale_share_pct_2011 = " %20.6f f7
