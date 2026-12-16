* Reprint the figures of question q693 of chain 920 from q693.csv (Stata; not run here).
* Which American grid cut the CO2 of each unit of its power the most in 2026?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q693.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = t_eia930:AECI_2025; expected 14633868.140331347
quietly summarize value if role == "t_eia930:AECI_2025"
assert r(N) == 1
scalar f1 = r(mean)
display "t_eia930:AECI_2025 = " %20.6f f1
* f2 = t_eia930:AECI_2026; expected 13218124.48585693
quietly summarize value if role == "t_eia930:AECI_2026"
assert r(N) == 1
scalar f2 = r(mean)
display "t_eia930:AECI_2026 = " %20.6f f2
* f3 = pct_eia930:AECI; expected -9.674432220504903
scalar f3 = (f2/f1-1)*100
display "pct_eia930:AECI = " %20.6f f3
* f4 = t_eia930:AZPS_2025; expected 10670751.854464352
quietly summarize value if role == "t_eia930:AZPS_2025"
assert r(N) == 1
scalar f4 = r(mean)
display "t_eia930:AZPS_2025 = " %20.6f f4
* f5 = t_eia930:AZPS_2026; expected 10811784.71256649
quietly summarize value if role == "t_eia930:AZPS_2026"
assert r(N) == 1
scalar f5 = r(mean)
display "t_eia930:AZPS_2026 = " %20.6f f5
* f6 = pct_eia930:AZPS; expected 1.321676860502885
scalar f6 = (f5/f4-1)*100
display "pct_eia930:AZPS = " %20.6f f6
* f7 = t_eia930:BPAT_2025; expected 2664862.484044941
quietly summarize value if role == "t_eia930:BPAT_2025"
assert r(N) == 1
scalar f7 = r(mean)
display "t_eia930:BPAT_2025 = " %20.6f f7
* f8 = t_eia930:BPAT_2026; expected 1770752.878605757
quietly summarize value if role == "t_eia930:BPAT_2026"
assert r(N) == 1
scalar f8 = r(mean)
display "t_eia930:BPAT_2026 = " %20.6f f8
* f9 = pct_eia930:BPAT; expected -33.551810301371845
scalar f9 = (f8/f7-1)*100
display "pct_eia930:BPAT = " %20.6f f9
* f10 = t_eia930:CAL_2025; expected 41660386.35144243
quietly summarize value if role == "t_eia930:CAL_2025"
assert r(N) == 1
scalar f10 = r(mean)
display "t_eia930:CAL_2025 = " %20.6f f10
* f11 = t_eia930:CAL_2026; expected 28443141.241253674
quietly summarize value if role == "t_eia930:CAL_2026"
assert r(N) == 1
scalar f11 = r(mean)
display "t_eia930:CAL_2026 = " %20.6f f11
* f12 = pct_eia930:CAL; expected -31.726170272857125
scalar f12 = (f11/f10-1)*100
display "pct_eia930:CAL = " %20.6f f12
* f13 = t_eia930:CAR_2025; expected 66910146.603468716
quietly summarize value if role == "t_eia930:CAR_2025"
assert r(N) == 1
scalar f13 = r(mean)
display "t_eia930:CAR_2025 = " %20.6f f13
* f14 = t_eia930:CAR_2026; expected 70575428.28526686
quietly summarize value if role == "t_eia930:CAR_2026"
assert r(N) == 1
scalar f14 = r(mean)
display "t_eia930:CAR_2026 = " %20.6f f14
* f15 = pct_eia930:CAR; expected 5.477916082772616
scalar f15 = (f14/f13-1)*100
display "pct_eia930:CAR = " %20.6f f15
* f16 = t_eia930:CENT_2025; expected 123194479.74250782
quietly summarize value if role == "t_eia930:CENT_2025"
assert r(N) == 1
scalar f16 = r(mean)
display "t_eia930:CENT_2025 = " %20.6f f16
* f17 = t_eia930:CENT_2026; expected 120509448.98248488
quietly summarize value if role == "t_eia930:CENT_2026"
assert r(N) == 1
scalar f17 = r(mean)
display "t_eia930:CENT_2026 = " %20.6f f17
* f18 = pct_eia930:CENT; expected -2.179505742168797
scalar f18 = (f17/f16-1)*100
display "pct_eia930:CENT = " %20.6f f18
* f19 = t_eia930:CPLE_2025; expected 13198048.693981733
quietly summarize value if role == "t_eia930:CPLE_2025"
assert r(N) == 1
scalar f19 = r(mean)
display "t_eia930:CPLE_2025 = " %20.6f f19
* f20 = t_eia930:CPLE_2026; expected 13840796.302393023
quietly summarize value if role == "t_eia930:CPLE_2026"
assert r(N) == 1
scalar f20 = r(mean)
display "t_eia930:CPLE_2026 = " %20.6f f20
* f21 = pct_eia930:CPLE; expected 4.870019980335272
scalar f21 = (f20/f19-1)*100
display "pct_eia930:CPLE = " %20.6f f21
* f22 = t_eia930:DUK_2025; expected 29765790.794489413
quietly summarize value if role == "t_eia930:DUK_2025"
assert r(N) == 1
scalar f22 = r(mean)
display "t_eia930:DUK_2025 = " %20.6f f22
* f23 = t_eia930:DUK_2026; expected 32459881.209530883
quietly summarize value if role == "t_eia930:DUK_2026"
assert r(N) == 1
scalar f23 = r(mean)
display "t_eia930:DUK_2026 = " %20.6f f23
* f24 = pct_eia930:DUK; expected 9.05096200414144
scalar f24 = (f23/f22-1)*100
display "pct_eia930:DUK = " %20.6f f24
* f25 = t_eia930:FLA_2025; expected 84152841.91313523
quietly summarize value if role == "t_eia930:FLA_2025"
assert r(N) == 1
scalar f25 = r(mean)
display "t_eia930:FLA_2025 = " %20.6f f25
* f26 = t_eia930:FLA_2026; expected 87488915.91518366
quietly summarize value if role == "t_eia930:FLA_2026"
assert r(N) == 1
scalar f26 = r(mean)
display "t_eia930:FLA_2026 = " %20.6f f26
* f27 = pct_eia930:FLA; expected 3.9643034343296746
scalar f27 = (f26/f25-1)*100
display "pct_eia930:FLA = " %20.6f f27
* f28 = t_eia930:FPC_2025; expected 18532340.850659847
quietly summarize value if role == "t_eia930:FPC_2025"
assert r(N) == 1
scalar f28 = r(mean)
display "t_eia930:FPC_2025 = " %20.6f f28
* f29 = t_eia930:FPC_2026; expected 19157599.673008252
quietly summarize value if role == "t_eia930:FPC_2026"
assert r(N) == 1
scalar f29 = r(mean)
display "t_eia930:FPC_2026 = " %20.6f f29
* f30 = pct_eia930:FPC; expected 3.373879357103138
scalar f30 = (f29/f28-1)*100
display "pct_eia930:FPC = " %20.6f f30
* f31 = t_eia930:FPL_2025; expected 34756019.99803065
quietly summarize value if role == "t_eia930:FPL_2025"
assert r(N) == 1
scalar f31 = r(mean)
display "t_eia930:FPL_2025 = " %20.6f f31
* f32 = t_eia930:FPL_2026; expected 36341571.07119682
quietly summarize value if role == "t_eia930:FPL_2026"
assert r(N) == 1
scalar f32 = r(mean)
display "t_eia930:FPL_2026 = " %20.6f f32
* f33 = pct_eia930:FPL; expected 4.561946601641997
scalar f33 = (f32/f31-1)*100
display "pct_eia930:FPL = " %20.6f f33
* f34 = t_eia930:LDWP_2025; expected 5746431.668780711
quietly summarize value if role == "t_eia930:LDWP_2025"
assert r(N) == 1
scalar f34 = r(mean)
display "t_eia930:LDWP_2025 = " %20.6f f34
* f35 = t_eia930:LDWP_2026; expected 4001959.8155626482
quietly summarize value if role == "t_eia930:LDWP_2026"
assert r(N) == 1
scalar f35 = r(mean)
display "t_eia930:LDWP_2026 = " %20.6f f35
* f36 = pct_eia930:LDWP; expected -30.35748015060289
scalar f36 = (f35/f34-1)*100
display "pct_eia930:LDWP = " %20.6f f36
* f37 = t_eia930:LGEE_2025; expected 27974312.820964135
quietly summarize value if role == "t_eia930:LGEE_2025"
assert r(N) == 1
scalar f37 = r(mean)
display "t_eia930:LGEE_2025 = " %20.6f f37
* f38 = t_eia930:LGEE_2026; expected 27048771.29110265
quietly summarize value if role == "t_eia930:LGEE_2026"
assert r(N) == 1
scalar f38 = r(mean)
display "t_eia930:LGEE_2026 = " %20.6f f38
* f39 = pct_eia930:LGEE; expected -3.308540716567221
scalar f39 = (f38/f37-1)*100
display "pct_eia930:LGEE = " %20.6f f39
* f40 = t_eia930:MIDA_2025; expected 276250236.95732015
quietly summarize value if role == "t_eia930:MIDA_2025"
assert r(N) == 1
scalar f40 = r(mean)
display "t_eia930:MIDA_2025 = " %20.6f f40
* f41 = t_eia930:MIDA_2026; expected 277639019.45125127
quietly summarize value if role == "t_eia930:MIDA_2026"
assert r(N) == 1
scalar f41 = r(mean)
display "t_eia930:MIDA_2026 = " %20.6f f41
* f42 = pct_eia930:MIDA; expected 0.5027262634151874
scalar f42 = (f41/f40-1)*100
display "pct_eia930:MIDA = " %20.6f f42
* f43 = t_eia930:MIDW_2025; expected 324166837.73156464
quietly summarize value if role == "t_eia930:MIDW_2025"
assert r(N) == 1
scalar f43 = r(mean)
display "t_eia930:MIDW_2025 = " %20.6f f43
* f44 = t_eia930:MIDW_2026; expected 311780789.08716416
quietly summarize value if role == "t_eia930:MIDW_2026"
assert r(N) == 1
scalar f44 = r(mean)
display "t_eia930:MIDW_2026 = " %20.6f f44
* f45 = pct_eia930:MIDW; expected -3.8208870256670413
scalar f45 = (f44/f43-1)*100
display "pct_eia930:MIDW = " %20.6f f45
* f46 = t_eia930:NE_2025; expected 23639366.17277722
quietly summarize value if role == "t_eia930:NE_2025"
assert r(N) == 1
scalar f46 = r(mean)
display "t_eia930:NE_2025 = " %20.6f f46
* f47 = t_eia930:NE_2026; expected 23687112.585850224
quietly summarize value if role == "t_eia930:NE_2026"
assert r(N) == 1
scalar f47 = r(mean)
display "t_eia930:NE_2026 = " %20.6f f47
* f48 = pct_eia930:NE; expected 0.20197839791487038
scalar f48 = (f47/f46-1)*100
display "pct_eia930:NE = " %20.6f f48
* f49 = t_eia930:NEVP_2025; expected 10621781.745319933
quietly summarize value if role == "t_eia930:NEVP_2025"
assert r(N) == 1
scalar f49 = r(mean)
display "t_eia930:NEVP_2025 = " %20.6f f49
* f50 = t_eia930:NEVP_2026; expected 10684825.978258412
quietly summarize value if role == "t_eia930:NEVP_2026"
assert r(N) == 1
scalar f50 = r(mean)
display "t_eia930:NEVP_2026 = " %20.6f f50
* f51 = pct_eia930:NEVP; expected 0.593537265687627
scalar f51 = (f50/f49-1)*100
display "pct_eia930:NEVP = " %20.6f f51
* f52 = t_eia930:NW_2025; expected 110249785.99446268
quietly summarize value if role == "t_eia930:NW_2025"
assert r(N) == 1
scalar f52 = r(mean)
display "t_eia930:NW_2025 = " %20.6f f52
* f53 = t_eia930:NW_2026; expected 86019484.7366805
quietly summarize value if role == "t_eia930:NW_2026"
assert r(N) == 1
scalar f53 = r(mean)
display "t_eia930:NW_2026 = " %20.6f f53
* f54 = pct_eia930:NW; expected -21.9776401733779
scalar f54 = (f53/f52-1)*100
display "pct_eia930:NW = " %20.6f f54
* f55 = t_eia930:NY_2025; expected 30293649.37627484
quietly summarize value if role == "t_eia930:NY_2025"
assert r(N) == 1
scalar f55 = r(mean)
display "t_eia930:NY_2025 = " %20.6f f55
* f56 = t_eia930:NY_2026; expected 30836499.37225593
quietly summarize value if role == "t_eia930:NY_2026"
assert r(N) == 1
scalar f56 = r(mean)
display "t_eia930:NY_2026 = " %20.6f f56
* f57 = pct_eia930:NY; expected 1.7919597247541663
scalar f57 = (f56/f55-1)*100
display "pct_eia930:NY = " %20.6f f57
* f58 = t_eia930:PACE_2025; expected 32146639.07305494
quietly summarize value if role == "t_eia930:PACE_2025"
assert r(N) == 1
scalar f58 = r(mean)
display "t_eia930:PACE_2025 = " %20.6f f58
* f59 = t_eia930:PACE_2026; expected 29716110.671661377
quietly summarize value if role == "t_eia930:PACE_2026"
assert r(N) == 1
scalar f59 = r(mean)
display "t_eia930:PACE_2026 = " %20.6f f59
* f60 = pct_eia930:PACE; expected -7.560754316711171
scalar f60 = (f59/f58-1)*100
display "pct_eia930:PACE = " %20.6f f60
* f61 = t_eia930:PSCO_2025; expected 16096205.252580767
quietly summarize value if role == "t_eia930:PSCO_2025"
assert r(N) == 1
scalar f61 = r(mean)
display "t_eia930:PSCO_2025 = " %20.6f f61
* f62 = t_eia930:PSCO_2026; expected 16366737.577535562
quietly summarize value if role == "t_eia930:PSCO_2026"
assert r(N) == 1
scalar f62 = r(mean)
display "t_eia930:PSCO_2026 = " %20.6f f62
* f63 = pct_eia930:PSCO; expected 1.6807211433354396
scalar f63 = (f62/f61-1)*100
display "pct_eia930:PSCO = " %20.6f f63
* f64 = t_eia930:SE_2025; expected 90585839.4573954
quietly summarize value if role == "t_eia930:SE_2025"
assert r(N) == 1
scalar f64 = r(mean)
display "t_eia930:SE_2025 = " %20.6f f64
* f65 = t_eia930:SE_2026; expected 94533969.38978635
quietly summarize value if role == "t_eia930:SE_2026"
assert r(N) == 1
scalar f65 = r(mean)
display "t_eia930:SE_2026 = " %20.6f f65
* f66 = pct_eia930:SE; expected 4.358440520107831
scalar f66 = (f65/f64-1)*100
display "pct_eia930:SE = " %20.6f f66
* f67 = t_eia930:SOCO_2025; expected 90603253.87665495
quietly summarize value if role == "t_eia930:SOCO_2025"
assert r(N) == 1
scalar f67 = r(mean)
display "t_eia930:SOCO_2025 = " %20.6f f67
* f68 = t_eia930:SOCO_2026; expected 94529992.06682384
quietly summarize value if role == "t_eia930:SOCO_2026"
assert r(N) == 1
scalar f68 = r(mean)
display "t_eia930:SOCO_2026 = " %20.6f f68
* f69 = pct_eia930:SOCO; expected 4.3339924584989475
scalar f69 = (f68/f67-1)*100
display "pct_eia930:SOCO = " %20.6f f69
* f70 = t_eia930:SRP_2025; expected 12066537.008402212
quietly summarize value if role == "t_eia930:SRP_2025"
assert r(N) == 1
scalar f70 = r(mean)
display "t_eia930:SRP_2025 = " %20.6f f70
* f71 = t_eia930:SRP_2026; expected 12635509.010234065
quietly summarize value if role == "t_eia930:SRP_2026"
assert r(N) == 1
scalar f71 = r(mean)
display "t_eia930:SRP_2026 = " %20.6f f71
* f72 = pct_eia930:SRP; expected 4.715288250768768
scalar f72 = (f71/f70-1)*100
display "pct_eia930:SRP = " %20.6f f72
* f73 = t_eia930:SW_2025; expected 37545511.18168401
quietly summarize value if role == "t_eia930:SW_2025"
assert r(N) == 1
scalar f73 = r(mean)
display "t_eia930:SW_2025 = " %20.6f f73
* f74 = t_eia930:SW_2026; expected 39035908.316320024
quietly summarize value if role == "t_eia930:SW_2026"
assert r(N) == 1
scalar f74 = r(mean)
display "t_eia930:SW_2026 = " %20.6f f74
* f75 = pct_eia930:SW; expected 3.9695747580154928
scalar f75 = (f74/f73-1)*100
display "pct_eia930:SW = " %20.6f f75
* f76 = t_eia930:TEN_2025; expected 47683706.46288049
quietly summarize value if role == "t_eia930:TEN_2025"
assert r(N) == 1
scalar f76 = r(mean)
display "t_eia930:TEN_2025 = " %20.6f f76
* f77 = t_eia930:TEN_2026; expected 46908532.153406665
quietly summarize value if role == "t_eia930:TEN_2026"
assert r(N) == 1
scalar f77 = r(mean)
display "t_eia930:TEN_2026 = " %20.6f f77
* f78 = pct_eia930:TEN; expected -1.6256586724802236
scalar f78 = (f77/f76-1)*100
display "pct_eia930:TEN = " %20.6f f78
* f79 = t_eia930:TEX_2025; expected 145840254.18326068
quietly summarize value if role == "t_eia930:TEX_2025"
assert r(N) == 1
scalar f79 = r(mean)
display "t_eia930:TEX_2025 = " %20.6f f79
* f80 = t_eia930:TEX_2026; expected 147932285.0038429
quietly summarize value if role == "t_eia930:TEX_2026"
assert r(N) == 1
scalar f80 = r(mean)
display "t_eia930:TEX_2026 = " %20.6f f80
* f81 = pct_eia930:TEX; expected 1.4344673439429023
scalar f81 = (f80/f79-1)*100
display "pct_eia930:TEX = " %20.6f f81
* f82 = t_eia930:TVA_2025; expected 47570843.61983986
quietly summarize value if role == "t_eia930:TVA_2025"
assert r(N) == 1
scalar f82 = r(mean)
display "t_eia930:TVA_2025 = " %20.6f f82
* f83 = t_eia930:TVA_2026; expected 48209446.55792539
quietly summarize value if role == "t_eia930:TVA_2026"
assert r(N) == 1
scalar f83 = r(mean)
display "t_eia930:TVA_2026 = " %20.6f f83
* f84 = pct_eia930:TVA; expected 1.342425085392418
scalar f84 = (f83/f82-1)*100
display "pct_eia930:TVA = " %20.6f f84
