* Reprint the figures of question q128 of chain 920 from q128.csv (Stata; not run here).
* Does the average home use more electricity in December or in July?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q128.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = kwh01; expected 152572719070.0
quietly summarize value if role == "kwh01"
assert r(N) == 1
scalar f1 = r(mean)
display "kwh01 = " %20.6f f1
* f2 = cust01; expected 144155681.0
quietly summarize value if role == "cust01"
assert r(N) == 1
scalar f2 = r(mean)
display "cust01 = " %20.6f f2
* f3 = per01; expected 1058.388528371629
scalar f3 = f1/f2
display "per01 = " %20.6f f3
* f4 = kwh02; expected 127739130630.0
quietly summarize value if role == "kwh02"
assert r(N) == 1
scalar f4 = r(mean)
display "kwh02 = " %20.6f f4
* f5 = cust02; expected 143388959.0
quietly summarize value if role == "cust02"
assert r(N) == 1
scalar f5 = r(mean)
display "cust02 = " %20.6f f5
* f6 = per02; expected 890.8575075853644
scalar f6 = f4/f5
display "per02 = " %20.6f f6
* f7 = kwh03; expected 109366793080.0
quietly summarize value if role == "kwh03"
assert r(N) == 1
scalar f7 = r(mean)
display "kwh03 = " %20.6f f7
* f8 = cust03; expected 144154376.0
quietly summarize value if role == "cust03"
assert r(N) == 1
scalar f8 = r(mean)
display "cust03 = " %20.6f f8
* f9 = per03; expected 758.6782733532834
scalar f9 = f7/f8
display "per03 = " %20.6f f9
* f10 = kwh04; expected 97750707010.0
quietly summarize value if role == "kwh04"
assert r(N) == 1
scalar f10 = r(mean)
display "kwh04 = " %20.6f f10
* f11 = cust04; expected 144508406.0
quietly summarize value if role == "cust04"
assert r(N) == 1
scalar f11 = r(mean)
display "cust04 = " %20.6f f11
* f12 = per04; expected 676.4361307120085
scalar f12 = f10/f11
display "per04 = " %20.6f f12
* f13 = kwh05; expected 105340693310.0
quietly summarize value if role == "kwh05"
assert r(N) == 1
scalar f13 = r(mean)
display "kwh05 = " %20.6f f13
* f14 = cust05; expected 144335376.0
quietly summarize value if role == "cust05"
assert r(N) == 1
scalar f14 = r(mean)
display "cust05 = " %20.6f f14
* f15 = per05; expected 729.8328118118458
scalar f15 = f13/f14
display "per05 = " %20.6f f15
* f16 = kwh06; expected 136083821110.00002
quietly summarize value if role == "kwh06"
assert r(N) == 1
scalar f16 = r(mean)
display "kwh06 = " %20.6f f16
* f17 = cust06; expected 144324652.0
quietly summarize value if role == "cust06"
assert r(N) == 1
scalar f17 = r(mean)
display "cust06 = " %20.6f f17
* f18 = per06; expected 942.9007395770476
scalar f18 = f16/f17
display "per06 = " %20.6f f18
* f19 = kwh07; expected 168524834540.0
quietly summarize value if role == "kwh07"
assert r(N) == 1
scalar f19 = r(mean)
display "kwh07 = " %20.6f f19
* f20 = cust07; expected 145008963.0
quietly summarize value if role == "cust07"
assert r(N) == 1
scalar f20 = r(mean)
display "cust07 = " %20.6f f20
* f21 = per07; expected 1162.168400169857
scalar f21 = f19/f20
display "per07 = " %20.6f f21
* f22 = kwh08; expected 155417636670.0
quietly summarize value if role == "kwh08"
assert r(N) == 1
scalar f22 = r(mean)
display "kwh08 = " %20.6f f22
* f23 = cust08; expected 144959597.0
quietly summarize value if role == "cust08"
assert r(N) == 1
scalar f23 = r(mean)
display "cust08 = " %20.6f f23
* f24 = per08; expected 1072.144513964122
scalar f24 = f22/f23
display "per08 = " %20.6f f24
* f25 = kwh09; expected 126878471730.0
quietly summarize value if role == "kwh09"
assert r(N) == 1
scalar f25 = r(mean)
display "kwh09 = " %20.6f f25
* f26 = cust09; expected 145593076.0
quietly summarize value if role == "cust09"
assert r(N) == 1
scalar f26 = r(mean)
display "cust09 = " %20.6f f26
* f27 = per09; expected 871.459517278143
scalar f27 = f25/f26
display "per09 = " %20.6f f27
* f28 = kwh10; expected 107376388090.0
quietly summarize value if role == "kwh10"
assert r(N) == 1
scalar f28 = r(mean)
display "kwh10 = " %20.6f f28
* f29 = cust10; expected 146117297.0
quietly summarize value if role == "cust10"
assert r(N) == 1
scalar f29 = r(mean)
display "cust10 = " %20.6f f29
* f30 = per10; expected 734.8643199305828
scalar f30 = f28/f29
display "per10 = " %20.6f f30
* f31 = kwh11; expected 101311097360.0
quietly summarize value if role == "kwh11"
assert r(N) == 1
scalar f31 = r(mean)
display "kwh11 = " %20.6f f31
* f32 = cust11; expected 144618739.0
quietly summarize value if role == "cust11"
assert r(N) == 1
scalar f32 = r(mean)
display "cust11 = " %20.6f f32
* f33 = per11; expected 700.5392113120279
scalar f33 = f31/f32
display "per11 = " %20.6f f33
* f34 = kwh12; expected 130788676500.0
quietly summarize value if role == "kwh12"
assert r(N) == 1
scalar f34 = r(mean)
display "kwh12 = " %20.6f f34
* f35 = cust12; expected 146445222.0
quietly summarize value if role == "cust12"
assert r(N) == 1
scalar f35 = r(mean)
display "cust12 = " %20.6f f35
* f36 = per12; expected 893.089407177791
scalar f36 = f34/f35
display "per12 = " %20.6f f36
* f37 = jul_over_dec; expected 1.3012900957389806
scalar f37 = f21/f36
display "jul_over_dec = " %20.6f f37
