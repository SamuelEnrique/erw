* Reprint the figures of question q206 of chain 920 from q206.csv (Stata; not run here).
* Of the natural gas the country burns, how much goes to making electricity, against heating homes?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q206.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = res_01; expected 4771340.0
quietly summarize value if role == "res01"
scalar f1 = r(sum)
display "res_01 = " %20.6f f1
* f2 = res_25; expected 4842571.0
quietly summarize value if role == "res25"
scalar f2 = r(sum)
display "res_25 = " %20.6f f2
* f3 = res_26; expected 2886921.0
quietly summarize value if role == "res26"
scalar f3 = r(sum)
display "res_26 = " %20.6f f3
* f4 = com_01; expected 3022710.0
quietly summarize value if role == "com01"
scalar f4 = r(sum)
display "com_01 = " %20.6f f4
* f5 = com_25; expected 3605656.0
quietly summarize value if role == "com25"
scalar f5 = r(sum)
display "com_25 = " %20.6f f5
* f6 = com_26; expected 2120897.0
quietly summarize value if role == "com26"
scalar f6 = r(sum)
display "com_26 = " %20.6f f6
* f7 = ind_01; expected 7344219.0
quietly summarize value if role == "ind01"
scalar f7 = r(sum)
display "ind_01 = " %20.6f f7
* f8 = ind_25; expected 8626093.0
quietly summarize value if role == "ind25"
scalar f8 = r(sum)
display "ind_25 = " %20.6f f8
* f9 = ind_26; expected 5028700.0
quietly summarize value if role == "ind26"
scalar f9 = r(sum)
display "ind_26 = " %20.6f f9
* f10 = pow_01; expected 5342301.0
quietly summarize value if role == "pow01"
scalar f10 = r(sum)
display "pow_01 = " %20.6f f10
* f11 = pow_25; expected 13054265.0
quietly summarize value if role == "pow25"
scalar f11 = r(sum)
display "pow_25 = " %20.6f f11
* f12 = pow_26; expected 7589883.0
quietly summarize value if role == "pow26"
scalar f12 = r(sum)
display "pow_26 = " %20.6f f12
* f13 = tot_01; expected 22238623.0
quietly summarize value if role == "tot01"
scalar f13 = r(sum)
display "tot_01 = " %20.6f f13
* f14 = tot_25; expected 33515700.0
quietly summarize value if role == "tot25"
scalar f14 = r(sum)
display "tot_25 = " %20.6f f14
* f15 = tot_26; expected 19638973.0
quietly summarize value if role == "tot26"
scalar f15 = r(sum)
display "tot_26 = " %20.6f f15
* f16 = res_share_01; expected 21.45519531492575
scalar f16 = f1/f13*100
display "res_share_01 = " %20.6f f16
* f17 = com_share_01; expected 13.592163507605665
scalar f17 = f4/f13*100
display "com_share_01 = " %20.6f f17
* f18 = ind_share_01; expected 33.02461218034948
scalar f18 = f7/f13*100
display "ind_share_01 = " %20.6f f18
* f19 = pow_share_01; expected 24.022624961986182
scalar f19 = f10/f13*100
display "pow_share_01 = " %20.6f f19
* f20 = res_share_25; expected 14.448664357301205
scalar f20 = f2/f14*100
display "res_share_25 = " %20.6f f20
* f21 = com_share_25; expected 10.758110378121298
scalar f21 = f5/f14*100
display "com_share_25 = " %20.6f f21
* f22 = ind_share_25; expected 25.737469305429993
scalar f22 = f8/f14*100
display "ind_share_25 = " %20.6f f22
* f23 = pow_share_25; expected 38.94970118481786
scalar f23 = f11/f14*100
display "pow_share_25 = " %20.6f f23
* f24 = res_share_26; expected 14.699959106822948
scalar f24 = f3/f15*100
display "res_share_26 = " %20.6f f24
* f25 = com_share_26; expected 10.799429277691864
scalar f25 = f6/f15*100
display "com_share_26 = " %20.6f f25
* f26 = ind_share_26; expected 25.605717773531232
scalar f26 = f9/f15*100
display "ind_share_26 = " %20.6f f26
* f27 = pow_share_26; expected 38.647046360316295
scalar f27 = f12/f15*100
display "pow_share_26 = " %20.6f f27
* f28 = pow_over_res_25; expected 2.6957302226441286
scalar f28 = f11/f2
display "pow_over_res_25 = " %20.6f f28
* f29 = pow_pct_01_25; expected 144.3565984020743
scalar f29 = (f11/f10-1)*100
display "pow_pct_01_25 = " %20.6f f29
* f30 = res_pct_01_25; expected 1.4928929818457615
scalar f30 = (f2/f1-1)*100
display "res_pct_01_25 = " %20.6f f30
