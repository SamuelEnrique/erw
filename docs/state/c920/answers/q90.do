* Reprint the figures of question q90 of chain 920 from q90.csv (Stata; not run here).
* Did heating oil and propane get dearer this winter than last?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q90.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = oil26; expected 6.126
quietly summarize value if role == "oil26"
scalar f1 = r(mean)
display "oil26 = " %20.6f f1
* f2 = oil25; expected 3.5413333333333337
quietly summarize value if role == "oil25"
scalar f2 = r(mean)
display "oil25 = " %20.6f f2
* f3 = oil_pct; expected 72.98569277108433
scalar f3 = (f1/f2-1)*100
display "oil_pct = " %20.6f f3
* f4 = oil26_weeks; expected 3.0
quietly summarize value if role == "oil26"
scalar f4 = r(N)
display "oil26_weeks = " %20.6f f4
* f5 = oil_winter; expected 4.011269230769231
quietly summarize value if role == "oil_w"
scalar f5 = r(mean)
display "oil_winter = " %20.6f f5
* f6 = oil_winter_weeks; expected 26.0
quietly summarize value if role == "oil_w"
scalar f6 = r(N)
display "oil_winter_weeks = " %20.6f f6
* f7 = oil12; expected 4.005
quietly summarize value if role == "oil12"
scalar f7 = r(mean)
display "oil12 = " %20.6f f7
* f8 = oil13; expected 3.8366666666666664
quietly summarize value if role == "oil13"
scalar f8 = r(mean)
display "oil13 = " %20.6f f8
* f9 = oil14; expected 3.502
quietly summarize value if role == "oil14"
scalar f9 = r(mean)
display "oil14 = " %20.6f f9
* f10 = oil15; expected 2.4303333333333335
quietly summarize value if role == "oil15"
scalar f10 = r(mean)
display "oil15 = " %20.6f f10
* f11 = oil16; expected 2.349
quietly summarize value if role == "oil16"
scalar f11 = r(mean)
display "oil16 = " %20.6f f11
* f12 = oil17; expected 2.659333333333333
quietly summarize value if role == "oil17"
scalar f12 = r(mean)
display "oil17 = " %20.6f f12
* f13 = oil18; expected 3.3346666666666667
quietly summarize value if role == "oil18"
scalar f13 = r(mean)
display "oil18 = " %20.6f f13
* f14 = oil19; expected 2.957333333333333
quietly summarize value if role == "oil19"
scalar f14 = r(mean)
display "oil19 = " %20.6f f14
* f15 = oil20; expected 2.1373333333333333
quietly summarize value if role == "oil20"
scalar f15 = r(mean)
display "oil20 = " %20.6f f15
* f16 = oil21; expected 3.275
quietly summarize value if role == "oil21"
scalar f16 = r(mean)
display "oil21 = " %20.6f f16
* f17 = oil22; expected 5.257333333333333
quietly summarize value if role == "oil22"
scalar f17 = r(mean)
display "oil22 = " %20.6f f17
* f18 = oil23; expected 4.329
quietly summarize value if role == "oil23"
scalar f18 = r(mean)
display "oil23 = " %20.6f f18
* f19 = oil24; expected 3.4979999999999998
quietly summarize value if role == "oil24"
scalar f19 = r(mean)
display "oil24 = " %20.6f f19
* f20 = propane26; expected 2.6359999999999997
quietly summarize value if role == "propane26"
scalar f20 = r(mean)
display "propane26 = " %20.6f f20
* f21 = propane25; expected 2.425
quietly summarize value if role == "propane25"
scalar f21 = r(mean)
display "propane25 = " %20.6f f21
* f22 = propane_pct; expected 8.701030927835053
scalar f22 = (f20/f21-1)*100
display "propane_pct = " %20.6f f22
* f23 = propane26_weeks; expected 3.0
quietly summarize value if role == "propane26"
scalar f23 = r(N)
display "propane26_weeks = " %20.6f f23
* f24 = propane_winter; expected 2.5526153846153843
quietly summarize value if role == "propane_w"
scalar f24 = r(mean)
display "propane_winter = " %20.6f f24
* f25 = propane_winter_weeks; expected 26.0
quietly summarize value if role == "propane_w"
scalar f25 = r(N)
display "propane_winter_weeks = " %20.6f f25
* f26 = propane12; expected 2.199666666666667
quietly summarize value if role == "propane12"
scalar f26 = r(mean)
display "propane12 = " %20.6f f26
* f27 = propane13; expected 2.3573333333333335
quietly summarize value if role == "propane13"
scalar f27 = r(mean)
display "propane13 = " %20.6f f27
* f28 = propane14; expected 2.3815
quietly summarize value if role == "propane14"
scalar f28 = r(mean)
display "propane14 = " %20.6f f28
* f29 = propane15; expected 1.9223333333333332
quietly summarize value if role == "propane15"
scalar f29 = r(mean)
display "propane15 = " %20.6f f29
* f30 = propane16; expected 2.018333333333333
quietly summarize value if role == "propane16"
scalar f30 = r(mean)
display "propane16 = " %20.6f f30
* f31 = propane17; expected 2.299
quietly summarize value if role == "propane17"
scalar f31 = r(mean)
display "propane17 = " %20.6f f31
* f32 = propane18; expected 2.387
quietly summarize value if role == "propane18"
scalar f32 = r(mean)
display "propane18 = " %20.6f f32
* f33 = propane19; expected 1.8419999999999999
quietly summarize value if role == "propane19"
scalar f33 = r(mean)
display "propane19 = " %20.6f f33
* f34 = propane20; expected 1.7796666666666667
quietly summarize value if role == "propane20"
scalar f34 = r(mean)
display "propane20 = " %20.6f f34
* f35 = propane21; expected 2.646
quietly summarize value if role == "propane21"
scalar f35 = r(mean)
display "propane21 = " %20.6f f35
* f36 = propane22; expected 2.6633333333333336
quietly summarize value if role == "propane22"
scalar f36 = r(mean)
display "propane22 = " %20.6f f36
* f37 = propane23; expected 2.3863333333333334
quietly summarize value if role == "propane23"
scalar f37 = r(mean)
display "propane23 = " %20.6f f37
* f38 = propane24; expected 2.416
quietly summarize value if role == "propane24"
scalar f38 = r(mean)
display "propane24 = " %20.6f f38
