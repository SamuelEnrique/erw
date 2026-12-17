* Reprint the figures of question q178 of chain 920 from q178.csv (Stata; not run here).
* Does Texas's wind blow harder at night than in the day?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q178.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = m00; expected 17249.152298850575
quietly summarize value if role == "h00"
scalar f1 = r(mean)
display "m00 = " %20.6f f1
* f2 = m01; expected 16882.96275071633
quietly summarize value if role == "h01"
scalar f2 = r(mean)
display "m01 = " %20.6f f2
* f3 = m02; expected 16435.749279538904
quietly summarize value if role == "h02"
scalar f3 = r(mean)
display "m02 = " %20.6f f3
* f4 = m03; expected 15776.324712643678
quietly summarize value if role == "h03"
scalar f4 = r(mean)
display "m03 = " %20.6f f4
* f5 = m04; expected 15175.169540229885
quietly summarize value if role == "h04"
scalar f5 = r(mean)
display "m04 = " %20.6f f5
* f6 = m05; expected 14584.08908045977
quietly summarize value if role == "h05"
scalar f6 = r(mean)
display "m05 = " %20.6f f6
* f7 = m06; expected 14056.813218390804
quietly summarize value if role == "h06"
scalar f7 = r(mean)
display "m06 = " %20.6f f7
* f8 = m07; expected 13391.781609195403
quietly summarize value if role == "h07"
scalar f8 = r(mean)
display "m07 = " %20.6f f8
* f9 = m08; expected 11929.698275862069
quietly summarize value if role == "h08"
scalar f9 = r(mean)
display "m08 = " %20.6f f9
* f10 = m09; expected 11082.80459770115
quietly summarize value if role == "h09"
scalar f10 = r(mean)
display "m09 = " %20.6f f10
* f11 = m10; expected 10897.379310344828
quietly summarize value if role == "h10"
scalar f11 = r(mean)
display "m10 = " %20.6f f11
* f12 = m11; expected 10534.76724137931
quietly summarize value if role == "h11"
scalar f12 = r(mean)
display "m11 = " %20.6f f12
* f13 = m12; expected 10186.92816091954
quietly summarize value if role == "h12"
scalar f13 = r(mean)
display "m12 = " %20.6f f13
* f14 = m13; expected 10154.752873563219
quietly summarize value if role == "h13"
scalar f14 = r(mean)
display "m13 = " %20.6f f14
* f15 = m14; expected 10413.55459770115
quietly summarize value if role == "h14"
scalar f15 = r(mean)
display "m14 = " %20.6f f15
* f16 = m15; expected 10879.540229885057
quietly summarize value if role == "h15"
scalar f16 = r(mean)
display "m15 = " %20.6f f16
* f17 = m16; expected 11510.330459770115
quietly summarize value if role == "h16"
scalar f17 = r(mean)
display "m16 = " %20.6f f17
* f18 = m17; expected 12276.28735632184
quietly summarize value if role == "h17"
scalar f18 = r(mean)
display "m17 = " %20.6f f18
* f19 = m18; expected 13300.03735632184
quietly summarize value if role == "h18"
scalar f19 = r(mean)
display "m18 = " %20.6f f19
* f20 = m19; expected 14483.80459770115
quietly summarize value if role == "h19"
scalar f20 = r(mean)
display "m19 = " %20.6f f20
* f21 = m20; expected 15473.669540229885
quietly summarize value if role == "h20"
scalar f21 = r(mean)
display "m20 = " %20.6f f21
* f22 = m21; expected 16462.313218390806
quietly summarize value if role == "h21"
scalar f22 = r(mean)
display "m21 = " %20.6f f22
* f23 = m22; expected 17107.545977011494
quietly summarize value if role == "h22"
scalar f23 = r(mean)
display "m22 = " %20.6f f23
* f24 = m23; expected 17318.91091954023
quietly summarize value if role == "h23"
scalar f24 = r(mean)
display "m23 = " %20.6f f24
* f25 = n00; expected 348.0
quietly summarize value if role == "h00"
scalar f25 = r(N)
display "n00 = " %20.6f f25
