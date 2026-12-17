* Reprint the figures of question q295 of chain 920 from q295.csv (Stata; not run here).
* In which month of the year do the country's dams make the most electricity?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q295.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = avg_01; expected 23526683.698400002
quietly summarize value if role == "m01"
scalar f1 = r(mean)
display "avg_01 = " %20.6f f1
* f2 = last_01; expected 20623811.76
quietly summarize value if role == "l01"
assert r(N) == 1
scalar f2 = r(mean)
display "last_01 = " %20.6f f2
* f3 = avg_02; expected 21109495.3328
quietly summarize value if role == "m02"
scalar f3 = r(mean)
display "avg_02 = " %20.6f f3
* f4 = last_02; expected 18852480.02
quietly summarize value if role == "l02"
assert r(N) == 1
scalar f4 = r(mean)
display "last_02 = " %20.6f f4
* f5 = avg_03; expected 23875748.4948
quietly summarize value if role == "m03"
scalar f5 = r(mean)
display "avg_03 = " %20.6f f5
* f6 = last_03; expected 22699906.0
quietly summarize value if role == "l03"
assert r(N) == 1
scalar f6 = r(mean)
display "last_03 = " %20.6f f6
* f7 = avg_04; expected 23963566.2416
quietly summarize value if role == "m04"
scalar f7 = r(mean)
display "avg_04 = " %20.6f f7
* f8 = last_04; expected 23472703.91
quietly summarize value if role == "l04"
assert r(N) == 1
scalar f8 = r(mean)
display "last_04 = " %20.6f f8
* f9 = avg_05; expected 27054734.8248
quietly summarize value if role == "m05"
scalar f9 = r(mean)
display "avg_05 = " %20.6f f9
* f10 = last_05; expected 25471243.47
quietly summarize value if role == "l05"
assert r(N) == 1
scalar f10 = r(mean)
display "last_05 = " %20.6f f10
* f11 = avg_06; expected 26262318.037199996
quietly summarize value if role == "m06"
scalar f11 = r(mean)
display "avg_06 = " %20.6f f11
* f12 = last_06; expected 22908912.09
quietly summarize value if role == "l06"
assert r(N) == 1
scalar f12 = r(mean)
display "last_06 = " %20.6f f12
* f13 = avg_07; expected 24184433.9584
quietly summarize value if role == "m07"
scalar f13 = r(mean)
display "avg_07 = " %20.6f f13
* f14 = last_07; expected 20370286.53
quietly summarize value if role == "l07"
assert r(N) == 1
scalar f14 = r(mean)
display "last_07 = " %20.6f f14
* f15 = avg_08; expected 21201121.1616
quietly summarize value if role == "m08"
scalar f15 = r(mean)
display "avg_08 = " %20.6f f15
* f16 = last_08; expected 19215558.62
quietly summarize value if role == "l08"
assert r(N) == 1
scalar f16 = r(mean)
display "last_08 = " %20.6f f16
* f17 = avg_09; expected 17333394.8428
quietly summarize value if role == "m09"
scalar f17 = r(mean)
display "avg_09 = " %20.6f f17
* f18 = last_09; expected 15000283.0
quietly summarize value if role == "l09"
assert r(N) == 1
scalar f18 = r(mean)
display "last_09 = " %20.6f f18
* f19 = avg_10; expected 17148724.393600002
quietly summarize value if role == "m10"
scalar f19 = r(mean)
display "avg_10 = " %20.6f f19
* f20 = last_10; expected 14815230.19
quietly summarize value if role == "l10"
assert r(N) == 1
scalar f20 = r(mean)
display "last_10 = " %20.6f f20
* f21 = avg_11; expected 18860964.9544
quietly summarize value if role == "m11"
scalar f21 = r(mean)
display "avg_11 = " %20.6f f21
* f22 = last_11; expected 16391713.15
quietly summarize value if role == "l11"
assert r(N) == 1
scalar f22 = r(mean)
display "last_11 = " %20.6f f22
* f23 = avg_12; expected 22001577.776
quietly summarize value if role == "m12"
scalar f23 = r(mean)
display "avg_12 = " %20.6f f23
* f24 = last_12; expected 21480447.04
quietly summarize value if role == "l12"
assert r(N) == 1
scalar f24 = r(mean)
display "last_12 = " %20.6f f24
