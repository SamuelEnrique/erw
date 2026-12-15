* Reprint the figures of question q177 of chain 920 from q177.csv (Stata; not run here).
* If you could run a dishwasher at any hour in Texas, when is power cheapest in December?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q177.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = m25_00; expected 32.31903225806452
quietly summarize value if role == "d25_00"
scalar f1 = r(mean)
display "m25_00 = " %20.6f f1
* f2 = m25_01; expected 31.90838709677419
quietly summarize value if role == "d25_01"
scalar f2 = r(mean)
display "m25_01 = " %20.6f f2
* f3 = m25_02; expected 31.426451612903225
quietly summarize value if role == "d25_02"
scalar f3 = r(mean)
display "m25_02 = " %20.6f f3
* f4 = m25_03; expected 31.727096774193548
quietly summarize value if role == "d25_03"
scalar f4 = r(mean)
display "m25_03 = " %20.6f f4
* f5 = m25_04; expected 33.836774193548386
quietly summarize value if role == "d25_04"
scalar f5 = r(mean)
display "m25_04 = " %20.6f f5
* f6 = m25_05; expected 40.402580645161294
quietly summarize value if role == "d25_05"
scalar f6 = r(mean)
display "m25_05 = " %20.6f f6
* f7 = m25_06; expected 45.91935483870968
quietly summarize value if role == "d25_06"
scalar f7 = r(mean)
display "m25_06 = " %20.6f f7
* f8 = m25_07; expected 46.61258064516129
quietly summarize value if role == "d25_07"
scalar f8 = r(mean)
display "m25_07 = " %20.6f f8
* f9 = m25_08; expected 33.99677419354839
quietly summarize value if role == "d25_08"
scalar f9 = r(mean)
display "m25_08 = " %20.6f f9
* f10 = m25_09; expected 26.556451612903224
quietly summarize value if role == "d25_09"
scalar f10 = r(mean)
display "m25_09 = " %20.6f f10
* f11 = m25_10; expected 24.04741935483871
quietly summarize value if role == "d25_10"
scalar f11 = r(mean)
display "m25_10 = " %20.6f f11
* f12 = m25_11; expected 21.909032258064514
quietly summarize value if role == "d25_11"
scalar f12 = r(mean)
display "m25_11 = " %20.6f f12
* f13 = m25_12; expected 20.208709677419357
quietly summarize value if role == "d25_12"
scalar f13 = r(mean)
display "m25_12 = " %20.6f f13
* f14 = m25_13; expected 19.111612903225808
quietly summarize value if role == "d25_13"
scalar f14 = r(mean)
display "m25_13 = " %20.6f f14
* f15 = m25_14; expected 18.446129032258067
quietly summarize value if role == "d25_14"
scalar f15 = r(mean)
display "m25_14 = " %20.6f f15
* f16 = m25_15; expected 20.365483870967743
quietly summarize value if role == "d25_15"
scalar f16 = r(mean)
display "m25_15 = " %20.6f f16
* f17 = m25_16; expected 34.75741935483871
quietly summarize value if role == "d25_16"
scalar f17 = r(mean)
display "m25_16 = " %20.6f f17
* f18 = m25_17; expected 50.51516129032258
quietly summarize value if role == "d25_17"
scalar f18 = r(mean)
display "m25_17 = " %20.6f f18
* f19 = m25_18; expected 48.11666666666667
quietly summarize value if role == "d25_18"
scalar f19 = r(mean)
display "m25_18 = " %20.6f f19
* f20 = m25_19; expected 44.31666666666667
quietly summarize value if role == "d25_19"
scalar f20 = r(mean)
display "m25_19 = " %20.6f f20
* f21 = m25_20; expected 41.061
quietly summarize value if role == "d25_20"
scalar f21 = r(mean)
display "m25_20 = " %20.6f f21
* f22 = m25_21; expected 37.747
quietly summarize value if role == "d25_21"
scalar f22 = r(mean)
display "m25_21 = " %20.6f f22
* f23 = m25_22; expected 35.516
quietly summarize value if role == "d25_22"
scalar f23 = r(mean)
display "m25_22 = " %20.6f f23
* f24 = m25_23; expected 31.545666666666666
quietly summarize value if role == "d25_23"
scalar f24 = r(mean)
display "m25_23 = " %20.6f f24
* f25 = n25_00; expected 31.0
quietly summarize value if role == "d25_00"
scalar f25 = r(N)
display "n25_00 = " %20.6f f25
* f26 = m26_00; expected 23.146428571428572
quietly summarize value if role == "d26_00"
scalar f26 = r(mean)
display "m26_00 = " %20.6f f26
* f27 = m26_01; expected 23.037857142857142
quietly summarize value if role == "d26_01"
scalar f27 = r(mean)
display "m26_01 = " %20.6f f27
* f28 = m26_02; expected 22.54642857142857
quietly summarize value if role == "d26_02"
scalar f28 = r(mean)
display "m26_02 = " %20.6f f28
* f29 = m26_03; expected 22.632857142857144
quietly summarize value if role == "d26_03"
scalar f29 = r(mean)
display "m26_03 = " %20.6f f29
* f30 = m26_04; expected 23.49785714285714
quietly summarize value if role == "d26_04"
scalar f30 = r(mean)
display "m26_04 = " %20.6f f30
* f31 = m26_05; expected 26.860714285714288
quietly summarize value if role == "d26_05"
scalar f31 = r(mean)
display "m26_05 = " %20.6f f31
* f32 = m26_06; expected 30.599285714285713
quietly summarize value if role == "d26_06"
scalar f32 = r(mean)
display "m26_06 = " %20.6f f32
* f33 = m26_07; expected 30.118571428571432
quietly summarize value if role == "d26_07"
scalar f33 = r(mean)
display "m26_07 = " %20.6f f33
* f34 = m26_08; expected 21.62
quietly summarize value if role == "d26_08"
scalar f34 = r(mean)
display "m26_08 = " %20.6f f34
* f35 = m26_09; expected 17.53142857142857
quietly summarize value if role == "d26_09"
scalar f35 = r(mean)
display "m26_09 = " %20.6f f35
* f36 = m26_10; expected 16.362142857142857
quietly summarize value if role == "d26_10"
scalar f36 = r(mean)
display "m26_10 = " %20.6f f36
* f37 = m26_11; expected 15.278571428571428
quietly summarize value if role == "d26_11"
scalar f37 = r(mean)
display "m26_11 = " %20.6f f37
* f38 = m26_12; expected 14.868571428571428
quietly summarize value if role == "d26_12"
scalar f38 = r(mean)
display "m26_12 = " %20.6f f38
* f39 = m26_13; expected 14.882142857142856
quietly summarize value if role == "d26_13"
scalar f39 = r(mean)
display "m26_13 = " %20.6f f39
* f40 = m26_14; expected 15.00357142857143
quietly summarize value if role == "d26_14"
scalar f40 = r(mean)
display "m26_14 = " %20.6f f40
* f41 = m26_15; expected 16.24142857142857
quietly summarize value if role == "d26_15"
scalar f41 = r(mean)
display "m26_15 = " %20.6f f41
* f42 = m26_16; expected 28.457857142857144
quietly summarize value if role == "d26_16"
scalar f42 = r(mean)
display "m26_16 = " %20.6f f42
* f43 = m26_17; expected 36.18214285714286
quietly summarize value if role == "d26_17"
scalar f43 = r(mean)
display "m26_17 = " %20.6f f43
* f44 = m26_18; expected 34.462666666666664
quietly summarize value if role == "d26_18"
scalar f44 = r(mean)
display "m26_18 = " %20.6f f44
* f45 = m26_19; expected 33.925333333333334
quietly summarize value if role == "d26_19"
scalar f45 = r(mean)
display "m26_19 = " %20.6f f45
* f46 = m26_20; expected 32.296
quietly summarize value if role == "d26_20"
scalar f46 = r(mean)
display "m26_20 = " %20.6f f46
* f47 = m26_21; expected 29.922666666666665
quietly summarize value if role == "d26_21"
scalar f47 = r(mean)
display "m26_21 = " %20.6f f47
* f48 = m26_22; expected 28.828666666666667
quietly summarize value if role == "d26_22"
scalar f48 = r(mean)
display "m26_22 = " %20.6f f48
* f49 = m26_23; expected 26.65266666666667
quietly summarize value if role == "d26_23"
scalar f49 = r(mean)
display "m26_23 = " %20.6f f49
* f50 = n26_00; expected 14.0
quietly summarize value if role == "d26_00"
scalar f50 = r(N)
display "n26_00 = " %20.6f f50
