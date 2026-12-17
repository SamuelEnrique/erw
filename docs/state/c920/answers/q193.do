* Reprint the figures of question q193 of chain 920 from q193.csv (Stata; not run here).
* At what hour of the day do Texas's grid batteries charge, and at what hour do they give power back?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q193.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = m00; expected -693.6522988505748
quietly summarize value if role == "h00"
scalar f1 = r(mean)
display "m00 = " %20.6f f1
* f2 = m01; expected -1114.919770773639
quietly summarize value if role == "h01"
scalar f2 = r(mean)
display "m01 = " %20.6f f2
* f3 = m02; expected -1274.7723342939482
quietly summarize value if role == "h02"
scalar f3 = r(mean)
display "m02 = " %20.6f f3
* f4 = m03; expected -1114.7729885057472
quietly summarize value if role == "h03"
scalar f4 = r(mean)
display "m03 = " %20.6f f4
* f5 = m04; expected -604.6091954022988
quietly summarize value if role == "h04"
scalar f5 = r(mean)
display "m04 = " %20.6f f5
* f6 = m05; expected 219.3764367816092
quietly summarize value if role == "h05"
scalar f6 = r(mean)
display "m05 = " %20.6f f6
* f7 = m06; expected 1641.9913793103449
quietly summarize value if role == "h06"
scalar f7 = r(mean)
display "m06 = " %20.6f f7
* f8 = m07; expected 1409.5229885057472
quietly summarize value if role == "h07"
scalar f8 = r(mean)
display "m07 = " %20.6f f8
* f9 = m08; expected -1803.5459770114942
quietly summarize value if role == "h08"
scalar f9 = r(mean)
display "m08 = " %20.6f f9
* f10 = m09; expected -4232.675287356322
quietly summarize value if role == "h09"
scalar f10 = r(mean)
display "m09 = " %20.6f f10
* f11 = m10; expected -4292.091954022989
quietly summarize value if role == "h10"
scalar f11 = r(mean)
display "m10 = " %20.6f f11
* f12 = m11; expected -3167.2787356321837
quietly summarize value if role == "h11"
scalar f12 = r(mean)
display "m11 = " %20.6f f12
* f13 = m12; expected -2215.551724137931
quietly summarize value if role == "h12"
scalar f13 = r(mean)
display "m12 = " %20.6f f13
* f14 = m13; expected -1676.91091954023
quietly summarize value if role == "h13"
scalar f14 = r(mean)
display "m13 = " %20.6f f14
* f15 = m14; expected -1449.7011494252874
quietly summarize value if role == "h14"
scalar f15 = r(mean)
display "m14 = " %20.6f f15
* f16 = m15; expected -1119.2183908045977
quietly summarize value if role == "h15"
scalar f16 = r(mean)
display "m15 = " %20.6f f16
* f17 = m16; expected -338.14080459770116
quietly summarize value if role == "h16"
scalar f17 = r(mean)
display "m16 = " %20.6f f17
* f18 = m17; expected 1067.0086206896551
quietly summarize value if role == "h17"
scalar f18 = r(mean)
display "m17 = " %20.6f f18
* f19 = m18; expected 2595.080459770115
quietly summarize value if role == "h18"
scalar f19 = r(mean)
display "m18 = " %20.6f f19
* f20 = m19; expected 4631.252873563219
quietly summarize value if role == "h19"
scalar f20 = r(mean)
display "m19 = " %20.6f f20
* f21 = m20; expected 4679.4885057471265
quietly summarize value if role == "h20"
scalar f21 = r(mean)
display "m20 = " %20.6f f21
* f22 = m21; expected 2691.609195402299
quietly summarize value if role == "h21"
scalar f22 = r(mean)
display "m21 = " %20.6f f22
* f23 = m22; expected 725.3103448275862
quietly summarize value if role == "h22"
scalar f23 = r(mean)
display "m22 = " %20.6f f23
* f24 = m23; expected -349.82758620689657
quietly summarize value if role == "h23"
scalar f24 = r(mean)
display "m23 = " %20.6f f24
* f25 = n00; expected 348.0
quietly summarize value if role == "h00"
scalar f25 = r(N)
display "n00 = " %20.6f f25
