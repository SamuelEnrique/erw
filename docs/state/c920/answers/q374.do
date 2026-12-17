* Reprint the figures of question q374 of chain 920 from q374.csv (Stata; not run here).
* What does a home solar system cost a watt now, against 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q374.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = usd_kw_2010_AZ; expected 5600.0
quietly summarize value if role == "p2010_AZ"
assert r(N) == 1
scalar f1 = r(mean)
display "usd_kw_2010_AZ = " %20.6f f1
* f2 = usd_kw_2023_AZ; expected 4088.525731
quietly summarize value if role == "p2023_AZ"
assert r(N) == 1
scalar f2 = r(mean)
display "usd_kw_2023_AZ = " %20.6f f2
* f3 = chg_AZ; expected -26.990611946428565
scalar f3 = (f2/f1-1)*100
display "chg_AZ = " %20.6f f3
* f4 = usd_kw_2010_CA; expected 6723.677249
quietly summarize value if role == "p2010_CA"
assert r(N) == 1
scalar f4 = r(mean)
display "usd_kw_2010_CA = " %20.6f f4
* f5 = usd_kw_2023_CA; expected 4150.0
quietly summarize value if role == "p2023_CA"
assert r(N) == 1
scalar f5 = r(mean)
display "usd_kw_2023_CA = " %20.6f f5
* f6 = chg_CA; expected -38.27782259154064
scalar f6 = (f5/f4-1)*100
display "chg_CA = " %20.6f f6
* f7 = usd_kw_2010_CO; expected 5789.306294
quietly summarize value if role == "p2010_CO"
assert r(N) == 1
scalar f7 = r(mean)
display "usd_kw_2010_CO = " %20.6f f7
* f8 = usd_kw_2023_CO; expected 4410.795455
quietly summarize value if role == "p2023_CO"
assert r(N) == 1
scalar f8 = r(mean)
display "usd_kw_2023_CO = " %20.6f f8
* f9 = chg_CO; expected -23.81133021807258
scalar f9 = (f8/f7-1)*100
display "chg_CO = " %20.6f f9
* f10 = usd_kw_2010_DE; expected 7849.206349
quietly summarize value if role == "p2010_DE"
assert r(N) == 1
scalar f10 = r(mean)
display "usd_kw_2010_DE = " %20.6f f10
* f11 = usd_kw_2023_DE; expected 4214.837398
quietly summarize value if role == "p2023_DE"
assert r(N) == 1
scalar f11 = r(mean)
display "usd_kw_2023_DE = " %20.6f f11
* f12 = chg_DE; expected -46.302374907789556
scalar f12 = (f11/f10-1)*100
display "chg_DE = " %20.6f f12
* f13 = usd_kw_2010_FL; expected 7142.857143
quietly summarize value if role == "p2010_FL"
assert r(N) == 1
scalar f13 = r(mean)
display "usd_kw_2010_FL = " %20.6f f13
* f14 = usd_kw_2023_FL; expected 4389.02439
quietly summarize value if role == "p2023_FL"
assert r(N) == 1
scalar f14 = r(mean)
display "usd_kw_2023_FL = " %20.6f f14
* f15 = chg_FL; expected -38.55365854122893
scalar f15 = (f14/f13-1)*100
display "chg_FL = " %20.6f f15
* f16 = usd_kw_2010_MA; expected 6789.601449
quietly summarize value if role == "p2010_MA"
assert r(N) == 1
scalar f16 = r(mean)
display "usd_kw_2010_MA = " %20.6f f16
* f17 = usd_kw_2023_MA; expected 3916.317332
quietly summarize value if role == "p2023_MA"
assert r(N) == 1
scalar f17 = r(mean)
display "usd_kw_2023_MA = " %20.6f f17
* f18 = chg_MA; expected -42.31889218509561
scalar f18 = (f17/f16-1)*100
display "chg_MA = " %20.6f f18
* f19 = usd_kw_2010_MN; expected 7333.333333
quietly summarize value if role == "p2010_MN"
assert r(N) == 1
scalar f19 = r(mean)
display "usd_kw_2010_MN = " %20.6f f19
* f20 = usd_kw_2023_MN; expected 4142.1875
quietly summarize value if role == "p2023_MN"
assert r(N) == 1
scalar f20 = r(mean)
display "usd_kw_2023_MN = " %20.6f f20
* f21 = chg_MN; expected -43.515624997432525
scalar f21 = (f20/f19-1)*100
display "chg_MN = " %20.6f f21
* f22 = usd_kw_2010_NH; expected 6056.708295
quietly summarize value if role == "p2010_NH"
assert r(N) == 1
scalar f22 = r(mean)
display "usd_kw_2010_NH = " %20.6f f22
* f23 = usd_kw_2023_NH; expected 3519.179894
quietly summarize value if role == "p2023_NH"
assert r(N) == 1
scalar f23 = r(mean)
display "usd_kw_2023_NH = " %20.6f f23
* f24 = chg_NH; expected -41.8961633515487
scalar f24 = (f23/f22-1)*100
display "chg_NH = " %20.6f f24
* f25 = usd_kw_2010_NY; expected 7000.0
quietly summarize value if role == "p2010_NY"
assert r(N) == 1
scalar f25 = r(mean)
display "usd_kw_2010_NY = " %20.6f f25
* f26 = usd_kw_2023_NY; expected 4120.0
quietly summarize value if role == "p2023_NY"
assert r(N) == 1
scalar f26 = r(mean)
display "usd_kw_2023_NY = " %20.6f f26
* f27 = chg_NY; expected -41.142857142857146
scalar f27 = (f26/f25-1)*100
display "chg_NY = " %20.6f f27
* f28 = usd_kw_2010_OR; expected 6761.160714
quietly summarize value if role == "p2010_OR"
assert r(N) == 1
scalar f28 = r(mean)
display "usd_kw_2010_OR = " %20.6f f28
* f29 = usd_kw_2023_OR; expected 3891.818182
quietly summarize value if role == "p2023_OR"
assert r(N) == 1
scalar f29 = r(mean)
display "usd_kw_2023_OR = " %20.6f f29
* f30 = chg_OR; expected -42.43860859657713
scalar f30 = (f29/f28-1)*100
display "chg_OR = " %20.6f f30
* f31 = usd_kw_2010_TX; expected 5783.783784
quietly summarize value if role == "p2010_TX"
assert r(N) == 1
scalar f31 = r(mean)
display "usd_kw_2010_TX = " %20.6f f31
* f32 = usd_kw_2023_TX; expected 4063.360882
quietly summarize value if role == "p2023_TX"
assert r(N) == 1
scalar f32 = r(mean)
display "usd_kw_2023_TX = " %20.6f f32
* f33 = chg_TX; expected -29.74562961290671
scalar f33 = (f32/f31-1)*100
display "chg_TX = " %20.6f f33
