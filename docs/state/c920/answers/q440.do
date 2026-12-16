* Reprint the figures of question q440 of chain 920 from q440.csv (Stata; not run here).
* How much more electricity does the government's outlook expect the country to use in 2050 than now?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q440.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mwh_2025_altelec; expected 4298274414.0
quietly summarize value if role == "altelec2025"
assert r(N) == 1
scalar f1 = r(mean)
display "mwh_2025_altelec = " %20.6f f1
* f2 = mwh_2050_altelec; expected 6031317383.0
quietly summarize value if role == "altelec2050"
assert r(N) == 1
scalar f2 = r(mean)
display "mwh_2050_altelec = " %20.6f f2
* f3 = change_altelec; expected 40.31950504033128
scalar f3 = (f2/f1-1)*100
display "change_altelec = " %20.6f f3
* f4 = mwh_2025_alttrnp; expected 4298184082.0
quietly summarize value if role == "alttrnp2025"
assert r(N) == 1
scalar f4 = r(mean)
display "mwh_2025_alttrnp = " %20.6f f4
* f5 = mwh_2050_alttrnp; expected 5439089355.0
quietly summarize value if role == "alttrnp2050"
assert r(N) == 1
scalar f5 = r(mean)
display "mwh_2050_alttrnp = " %20.6f f5
* f6 = change_alttrnp; expected 26.543890425212368
scalar f6 = (f5/f4-1)*100
display "change_alttrnp = " %20.6f f6
* f7 = mwh_2025_cb2026; expected 4298273438.0
quietly summarize value if role == "cb20262025"
assert r(N) == 1
scalar f7 = r(mean)
display "mwh_2025_cb2026 = " %20.6f f7
* f8 = mwh_2050_cb2026; expected 5995214844.0
quietly summarize value if role == "cb20262050"
assert r(N) == 1
scalar f8 = r(mean)
display "mwh_2050_cb2026 = " %20.6f f8
* f9 = change_cb2026; expected 39.47960571790872
scalar f9 = (f8/f7-1)*100
display "change_cb2026 = " %20.6f f9
* f10 = mwh_2025_electrnp; expected 4298182617.0
quietly summarize value if role == "electrnp2025"
assert r(N) == 1
scalar f10 = r(mean)
display "mwh_2025_electrnp = " %20.6f f10
* f11 = mwh_2050_electrnp; expected 5477446777.0
quietly summarize value if role == "electrnp2050"
assert r(N) == 1
scalar f11 = r(mean)
display "mwh_2050_electrnp = " %20.6f f11
* f12 = change_electrnp; expected 27.436343801117747
scalar f12 = (f11/f10-1)*100
display "change_electrnp = " %20.6f f12
* f13 = mwh_2025_highZTC; expected 4298280762.0
quietly summarize value if role == "highZTC2025"
assert r(N) == 1
scalar f13 = r(mean)
display "mwh_2025_highZTC = " %20.6f f13
* f14 = mwh_2050_highZTC; expected 5990945312.0
quietly summarize value if role == "highZTC2050"
assert r(N) == 1
scalar f14 = r(mean)
display "mwh_2050_highZTC = " %20.6f f14
* f15 = change_highZTC; expected 39.38003689671494
scalar f15 = (f14/f13-1)*100
display "change_highZTC = " %20.6f f15
* f16 = mwh_2025_higheldmd; expected 4298276855.0
quietly summarize value if role == "higheldmd2025"
assert r(N) == 1
scalar f16 = r(mean)
display "mwh_2025_higheldmd = " %20.6f f16
* f17 = mwh_2050_higheldmd; expected 6469613770.0
quietly summarize value if role == "higheldmd2050"
assert r(N) == 1
scalar f17 = r(mean)
display "mwh_2050_higheldmd = " %20.6f f17
* f18 = change_higheldmd; expected 50.51645085341996
scalar f18 = (f17/f16-1)*100
display "change_higheldmd = " %20.6f f18
* f19 = mwh_2025_highogs; expected 4298273438.0
quietly summarize value if role == "highogs2025"
assert r(N) == 1
scalar f19 = r(mean)
display "mwh_2025_highogs = " %20.6f f19
* f20 = mwh_2050_highogs; expected 6104432617.0
quietly summarize value if role == "highogs2050"
assert r(N) == 1
scalar f20 = r(mean)
display "mwh_2050_highogs = " %20.6f f20
* f21 = change_highogs; expected 42.02057419223686
scalar f21 = (f20/f19-1)*100
display "change_highogs = " %20.6f f21
* f22 = mwh_2025_hm2026; expected 4299468750.0
quietly summarize value if role == "hm20262025"
assert r(N) == 1
scalar f22 = r(mean)
display "mwh_2025_hm2026 = " %20.6f f22
* f23 = mwh_2050_hm2026; expected 6343937988.0
quietly summarize value if role == "hm20262050"
assert r(N) == 1
scalar f23 = r(mean)
display "mwh_2050_hm2026 = " %20.6f f23
* f24 = change_hm2026; expected 47.55167107564162
scalar f24 = (f23/f22-1)*100
display "change_hm2026 = " %20.6f f24
* f25 = mwh_2025_lm2026; expected 4296988281.0
quietly summarize value if role == "lm20262025"
assert r(N) == 1
scalar f25 = r(mean)
display "mwh_2025_lm2026 = " %20.6f f25
* f26 = mwh_2050_lm2026; expected 5677584473.0
quietly summarize value if role == "lm20262050"
assert r(N) == 1
scalar f26 = r(mean)
display "mwh_2050_lm2026 = " %20.6f f26
* f27 = change_lm2026; expected 32.12939160445431
scalar f27 = (f26/f25-1)*100
display "change_lm2026 = " %20.6f f27
* f28 = mwh_2025_lowZTC; expected 4298280762.0
quietly summarize value if role == "lowZTC2025"
assert r(N) == 1
scalar f28 = r(mean)
display "mwh_2025_lowZTC = " %20.6f f28
* f29 = mwh_2050_lowZTC; expected 6024969727.0
quietly summarize value if role == "lowZTC2050"
assert r(N) == 1
scalar f29 = r(mean)
display "mwh_2050_lowZTC = " %20.6f f29
* f30 = change_lowZTC; expected 40.171618854338575
scalar f30 = (f29/f28-1)*100
display "change_lowZTC = " %20.6f f30
* f31 = mwh_2025_lowogs; expected 4298274414.0
quietly summarize value if role == "lowogs2025"
assert r(N) == 1
scalar f31 = r(mean)
display "mwh_2025_lowogs = " %20.6f f31
* f32 = mwh_2050_lowogs; expected 5794699219.0
quietly summarize value if role == "lowogs2050"
assert r(N) == 1
scalar f32 = r(mean)
display "mwh_2050_lowogs = " %20.6f f32
* f33 = change_lowogs; expected 34.81454790615424
scalar f33 = (f32/f31-1)*100
display "change_lowogs = " %20.6f f33
