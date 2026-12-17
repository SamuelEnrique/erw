* Reprint the figures of question q119 of chain 920 from q119.csv (Stata; not run here).
* At what hour of the day was the US grid cleanest, on average, in 2026?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q119.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = h00; expected 342.62995135135134
quietly summarize value if role == "h00"
scalar f1 = r(mean)
display "h00 = " %20.6f f1
* f2 = h01; expected 343.4077646706587
quietly summarize value if role == "h01"
scalar f2 = r(mean)
display "h01 = " %20.6f f2
* f3 = h02; expected 343.3114213855422
quietly summarize value if role == "h02"
scalar f3 = r(mean)
display "h02 = " %20.6f f3
* f4 = h03; expected 343.34287327327326
quietly summarize value if role == "h03"
scalar f4 = r(mean)
display "h03 = " %20.6f f4
* f5 = h04; expected 344.54206696696696
quietly summarize value if role == "h04"
scalar f5 = r(mean)
display "h04 = " %20.6f f5
* f6 = h05; expected 346.6916846846847
quietly summarize value if role == "h05"
scalar f6 = r(mean)
display "h05 = " %20.6f f6
* f7 = h06; expected 349.5790915915916
quietly summarize value if role == "h06"
scalar f7 = r(mean)
display "h06 = " %20.6f f7
* f8 = h07; expected 349.3559966966967
quietly summarize value if role == "h07"
scalar f8 = r(mean)
display "h07 = " %20.6f f8
* f9 = h08; expected 338.9333993993994
quietly summarize value if role == "h08"
scalar f9 = r(mean)
display "h08 = " %20.6f f9
* f10 = h09; expected 320.76151831831834
quietly summarize value if role == "h09"
scalar f10 = r(mean)
display "h09 = " %20.6f f10
* f11 = h10; expected 307.7070828828829
quietly summarize value if role == "h10"
scalar f11 = r(mean)
display "h10 = " %20.6f f11
* f12 = h11; expected 301.7260183183183
quietly summarize value if role == "h11"
scalar f12 = r(mean)
display "h11 = " %20.6f f12
* f13 = h12; expected 300.37599609609606
quietly summarize value if role == "h12"
scalar f13 = r(mean)
display "h12 = " %20.6f f13
* f14 = h13; expected 301.2669246246246
quietly summarize value if role == "h13"
scalar f14 = r(mean)
display "h13 = " %20.6f f14
* f15 = h14; expected 302.64647897897896
quietly summarize value if role == "h14"
scalar f15 = r(mean)
display "h14 = " %20.6f f15
* f16 = h15; expected 304.3492369369369
quietly summarize value if role == "h15"
scalar f16 = r(mean)
display "h15 = " %20.6f f16
* f17 = h16; expected 308.50084654654654
quietly summarize value if role == "h16"
scalar f17 = r(mean)
display "h16 = " %20.6f f17
* f18 = h17; expected 316.18146786786787
quietly summarize value if role == "h17"
scalar f18 = r(mean)
display "h17 = " %20.6f f18
* f19 = h18; expected 326.6599396396397
quietly summarize value if role == "h18"
scalar f19 = r(mean)
display "h18 = " %20.6f f19
* f20 = h19; expected 337.4334313253012
quietly summarize value if role == "h19"
scalar f20 = r(mean)
display "h19 = " %20.6f f20
* f21 = h20; expected 345.21083102409636
quietly summarize value if role == "h20"
scalar f21 = r(mean)
display "h20 = " %20.6f f21
* f22 = h21; expected 348.97549427710845
quietly summarize value if role == "h21"
scalar f22 = r(mean)
display "h21 = " %20.6f f22
* f23 = h22; expected 349.4523771084337
quietly summarize value if role == "h22"
scalar f23 = r(mean)
display "h22 = " %20.6f f23
* f24 = h23; expected 347.2780978915663
quietly summarize value if role == "h23"
scalar f24 = r(mean)
display "h23 = " %20.6f f24
* f25 = hours; expected 333.0
quietly summarize value if role == "h00"
scalar f25 = r(N)
display "hours = " %20.6f f25
