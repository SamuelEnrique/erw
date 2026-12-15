* Reprint the figures of question q130 of chain 920 from q130.csv (Stata; not run here).
* How many more dollars does the richest group of households spend on home energy than the poorest, and as a share of income?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q130.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = ami_0_30_ch; expected 32693382562.938946
quietly summarize value if role == "ami_0_30_ch"
scalar f1 = r(sum)
display "ami_0_30_ch = " %20.6f f1
* f2 = ami_0_30_ih; expected 202595800236.85168
quietly summarize value if role == "ami_0_30_ih"
scalar f2 = r(sum)
display "ami_0_30_ih = " %20.6f f2
* f3 = ami_0_30_h; expected 16354595.5226
quietly summarize value if role == "ami_0_30_h"
scalar f3 = r(sum)
display "ami_0_30_h = " %20.6f f3
* f4 = ami_0_30_cost; expected 1999.0333920371672
scalar f4 = f1/f3
display "ami_0_30_cost = " %20.6f f4
* f5 = ami_0_30_income; expected 12387.698610882164
scalar f5 = f2/f3
display "ami_0_30_income = " %20.6f f5
* f6 = ami_0_30_burden; expected 16.137245947209966
scalar f6 = f1/f2*100
display "ami_0_30_burden = " %20.6f f6
* f7 = ami_0_30_states; expected 51.0
quietly summarize value if role == "ami_0_30_h"
scalar f7 = r(N)
display "ami_0_30_states = " %20.6f f7
* f8 = ami_150_up_ch; expected 98535632524.55429
quietly summarize value if role == "ami_150_up_ch"
scalar f8 = r(sum)
display "ami_150_up_ch = " %20.6f f8
* f9 = ami_150_up_ih; expected 7242104078823.996
quietly summarize value if role == "ami_150_up_ih"
scalar f9 = r(sum)
display "ami_150_up_ih = " %20.6f f9
* f10 = ami_150_up_h; expected 35025283.8559
quietly summarize value if role == "ami_150_up_h"
scalar f10 = r(sum)
display "ami_150_up_h = " %20.6f f10
* f11 = ami_150_up_cost; expected 2813.271490673615
scalar f11 = f8/f10
display "ami_150_up_cost = " %20.6f f11
* f12 = ami_150_up_income; expected 206767.89112171796
scalar f12 = f9/f10
display "ami_150_up_income = " %20.6f f12
* f13 = ami_150_up_burden; expected 1.3605939855610987
scalar f13 = f8/f9*100
display "ami_150_up_burden = " %20.6f f13
* f14 = ami_150_up_states; expected 51.0
quietly summarize value if role == "ami_150_up_h"
scalar f14 = r(N)
display "ami_150_up_states = " %20.6f f14
* f15 = rich_over_poor_cost; expected 1.4073159067176348
scalar f15 = f11/f4
display "rich_over_poor_cost = " %20.6f f15
* f16 = rich_minus_poor_cost; expected 814.2380986364478
scalar f16 = f11-f4
display "rich_minus_poor_cost = " %20.6f f16
* f17 = poor_over_rich_burden; expected 11.86044192349938
scalar f17 = f6/f13
display "poor_over_rich_burden = " %20.6f f17
