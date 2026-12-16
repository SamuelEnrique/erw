* Reprint the figures of question q237 of chain 920 from q237.csv (Stata; not run here).
* How much of the electricity the country makes never reaches a paying customer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q237.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = loss_1990; expected 205939310.0
quietly summarize value if role == "loss1990"
assert r(N) == 1
scalar f1 = r(mean)
display "loss_1990 = " %20.6f f1
* f2 = tot_1990; expected 3056272735.0
quietly summarize value if role == "tot1990"
assert r(N) == 1
scalar f2 = r(mean)
display "tot_1990 = " %20.6f f2
* f3 = loss_pct_1990; expected 6.73825040683092
scalar f3 = f1/f2*100
display "loss_pct_1990 = " %20.6f f3
* f4 = direct_1990; expected 124368001.0
quietly summarize value if role == "direct1990"
assert r(N) == 1
scalar f4 = r(mean)
display "direct_1990 = " %20.6f f4
* f5 = direct_pct_1990; expected 4.069270375505281
scalar f5 = f4/f2*100
display "direct_pct_1990 = " %20.6f f5
* f6 = unacc_1990; expected 2831362918.0
quietly summarize value if role == "unacc1990"
assert r(N) == 1
scalar f6 = r(mean)
display "unacc_1990 = " %20.6f f6
* f7 = unacc_pct_1990; expected 92.64104232503975
scalar f7 = f6/f2*100
display "unacc_pct_1990 = " %20.6f f7
* f8 = sold_1990; expected 2712554665.0
quietly summarize value if role == "sold1990"
assert r(N) == 1
scalar f8 = r(mean)
display "sold_1990 = " %20.6f f8
* f9 = sold_pct_1990; expected 88.75368464130214
scalar f9 = f8/f2*100
display "sold_pct_1990 = " %20.6f f9
* f10 = loss_1991; expected 212079843.0
quietly summarize value if role == "loss1991"
assert r(N) == 1
scalar f10 = r(mean)
display "loss_1991 = " %20.6f f10
* f11 = tot_1991; expected 3095729919.0
quietly summarize value if role == "tot1991"
assert r(N) == 1
scalar f11 = r(mean)
display "tot_1991 = " %20.6f f11
* f12 = loss_pct_1991; expected 6.850721753805552
scalar f12 = f10/f11*100
display "loss_pct_1991 = " %20.6f f12
* f13 = direct_1991; expected 124057179.0
quietly summarize value if role == "direct1991"
assert r(N) == 1
scalar f13 = r(mean)
display "direct_1991 = " %20.6f f13
* f14 = direct_pct_1991; expected 4.007364409879582
scalar f14 = f13/f11*100
display "direct_pct_1991 = " %20.6f f14
* f15 = unacc_1991; expected 2878459437.0
quietly summarize value if role == "unacc1991"
assert r(N) == 1
scalar f15 = r(mean)
display "unacc_1991 = " %20.6f f15
* f16 = unacc_pct_1991; expected 92.98160732089367
scalar f16 = f15/f11*100
display "unacc_pct_1991 = " %20.6f f16
* f17 = sold_1991; expected 2762003040.0
quietly summarize value if role == "sold1991"
assert r(N) == 1
scalar f17 = r(mean)
display "sold_1991 = " %20.6f f17
* f18 = sold_pct_1991; expected 89.21976762405028
scalar f18 = f17/f11*100
display "sold_pct_1991 = " %20.6f f18
* f19 = loss_1992; expected 218454479.0
quietly summarize value if role == "loss1992"
assert r(N) == 1
scalar f19 = r(mean)
display "loss_1992 = " %20.6f f19
* f20 = tot_1992; expected 3112128807.0
quietly summarize value if role == "tot1992"
assert r(N) == 1
scalar f20 = r(mean)
display "tot_1992 = " %20.6f f20
* f21 = loss_pct_1992; expected 7.019454930934675
scalar f21 = f19/f20*100
display "loss_pct_1992 = " %20.6f f21
* f22 = direct_1992; expected 133841242.0
quietly summarize value if role == "direct1992"
assert r(N) == 1
scalar f22 = r(mean)
display "direct_1992 = " %20.6f f22
* f23 = direct_pct_1992; expected 4.300633113223196
scalar f23 = f22/f20*100
display "direct_pct_1992 = " %20.6f f23
* f24 = unacc_1992; expected 2888913951.0
quietly summarize value if role == "unacc1992"
assert r(N) == 1
scalar f24 = r(mean)
display "unacc_1992 = " %20.6f f24
* f25 = unacc_pct_1992; expected 92.82758298763434
scalar f25 = f24/f20*100
display "unacc_pct_1992 = " %20.6f f25
* f26 = sold_1992; expected 2763365449.0
quietly summarize value if role == "sold1992"
assert r(N) == 1
scalar f26 = r(mean)
display "sold_1992 = " %20.6f f26
* f27 = sold_pct_1992; expected 88.79341506638353
scalar f27 = f26/f20*100
display "sold_pct_1992 = " %20.6f f27
* f28 = loss_1993; expected 229013278.0
quietly summarize value if role == "loss1993"
assert r(N) == 1
scalar f28 = r(mean)
display "loss_1993 = " %20.6f f28
* f29 = tot_1993; expected 3228548621.0
quietly summarize value if role == "tot1993"
assert r(N) == 1
scalar f29 = r(mean)
display "tot_1993 = " %20.6f f29
* f30 = loss_pct_1993; expected 7.09338172918908
scalar f30 = f28/f29*100
display "loss_pct_1993 = " %20.6f f30
* f31 = direct_1993; expected 139237874.0
quietly summarize value if role == "direct1993"
assert r(N) == 1
scalar f31 = r(mean)
display "direct_1993 = " %20.6f f31
* f32 = direct_pct_1993; expected 4.312707979502966
scalar f32 = f31/f29*100
display "direct_pct_1993 = " %20.6f f32
* f33 = unacc_1993; expected 2992993752.0
quietly summarize value if role == "unacc1993"
assert r(N) == 1
scalar f33 = r(mean)
display "unacc_1993 = " %20.6f f33
* f34 = unacc_pct_1993; expected 92.7040011890222
scalar f34 = f33/f29*100
display "unacc_pct_1993 = " %20.6f f34
* f35 = sold_1993; expected 2861462340.0
quietly summarize value if role == "sold1993"
assert r(N) == 1
scalar f35 = r(mean)
display "sold_1993 = " %20.6f f35
* f36 = sold_pct_1993; expected 88.62999062141118
scalar f36 = f35/f29*100
display "sold_pct_1993 = " %20.6f f36
* f37 = loss_1994; expected 222927982.0
quietly summarize value if role == "loss1994"
assert r(N) == 1
scalar f37 = r(mean)
display "loss_1994 = " %20.6f f37
* f38 = tot_1994; expected 3294355567.0
quietly summarize value if role == "tot1994"
assert r(N) == 1
scalar f38 = r(mean)
display "tot_1994 = " %20.6f f38
* f39 = loss_pct_1994; expected 6.7669678474630786
scalar f39 = f37/f38*100
display "loss_pct_1994 = " %20.6f f39
* f40 = direct_1994; expected 146325329.0
quietly summarize value if role == "direct1994"
assert r(N) == 1
scalar f40 = r(mean)
display "direct_1994 = " %20.6f f40
* f41 = direct_pct_1994; expected 4.441698111332012
scalar f41 = f40/f38*100
display "direct_pct_1994 = " %20.6f f41
* f42 = unacc_1994; expected 3066336815.0
quietly summarize value if role == "unacc1994"
assert r(N) == 1
scalar f42 = r(mean)
display "unacc_1994 = " %20.6f f42
* f43 = unacc_pct_1994; expected 93.07850208143607
scalar f43 = f42/f38*100
display "unacc_pct_1994 = " %20.6f f43
* f44 = sold_1994; expected 2934562864.0
quietly summarize value if role == "sold1994"
assert r(N) == 1
scalar f44 = r(mean)
display "sold_1994 = " %20.6f f44
* f45 = sold_pct_1994; expected 89.078510328269
scalar f45 = f44/f38*100
display "sold_pct_1994 = " %20.6f f45
* f46 = loss_1995; expected 229989806.0
quietly summarize value if role == "loss1995"
assert r(N) == 1
scalar f46 = r(mean)
display "loss_1995 = " %20.6f f46
* f47 = tot_1995; expected 3396340894.0
quietly summarize value if role == "tot1995"
assert r(N) == 1
scalar f47 = r(mean)
display "tot_1995 = " %20.6f f47
* f48 = loss_pct_1995; expected 6.771693807482683
scalar f48 = f46/f47*100
display "loss_pct_1995 = " %20.6f f48
* f49 = direct_1995; expected 150676542.0
quietly summarize value if role == "direct1995"
assert r(N) == 1
scalar f49 = r(mean)
display "direct_1995 = " %20.6f f49
* f50 = direct_pct_1995; expected 4.436437527993325
scalar f50 = f49/f47*100
display "direct_pct_1995 = " %20.6f f50
* f51 = unacc_1995; expected 3159564460.0
quietly summarize value if role == "unacc1995"
assert r(N) == 1
scalar f51 = r(mean)
display "unacc_1995 = " %20.6f f51
* f52 = unacc_pct_1995; expected 93.02848443693355
scalar f52 = f51/f47*100
display "unacc_pct_1995 = " %20.6f f52
* f53 = sold_1995; expected 3013286589.0
quietly summarize value if role == "sold1995"
assert r(N) == 1
scalar f53 = r(mean)
display "sold_1995 = " %20.6f f53
* f54 = sold_pct_1995; expected 88.7215589672784
scalar f54 = f53/f47*100
display "sold_pct_1995 = " %20.6f f54
* f55 = loss_1996; expected 240714722.0
quietly summarize value if role == "loss1996"
assert r(N) == 1
scalar f55 = r(mean)
display "loss_1996 = " %20.6f f55
* f56 = tot_1996; expected 3487684152.0
quietly summarize value if role == "tot1996"
assert r(N) == 1
scalar f56 = r(mean)
display "tot_1996 = " %20.6f f56
* f57 = loss_pct_1996; expected 6.901849809477817
scalar f57 = f55/f56*100
display "loss_pct_1996 = " %20.6f f57
* f58 = direct_1996; expected 152638016.0
quietly summarize value if role == "direct1996"
assert r(N) == 1
scalar f58 = r(mean)
display "direct_1996 = " %20.6f f58
* f59 = direct_pct_1996; expected 4.3764862111286735
scalar f59 = f58/f56*100
display "direct_pct_1996 = " %20.6f f59
* f60 = unacc_1996; expected 3240413679.0
quietly summarize value if role == "unacc1996"
assert r(N) == 1
scalar f60 = r(mean)
display "unacc_1996 = " %20.6f f60
* f61 = unacc_pct_1996; expected 92.91018159261344
scalar f61 = f60/f56*100
display "unacc_pct_1996 = " %20.6f f61
* f62 = sold_1996; expected 3101127023.0
quietly summarize value if role == "sold1996"
assert r(N) == 1
scalar f62 = r(mean)
display "sold_1996 = " %20.6f f62
* f63 = sold_pct_1996; expected 88.91650986290344
scalar f63 = f62/f56*100
display "sold_pct_1996 = " %20.6f f63
* f64 = loss_1997; expected 237169405.0
quietly summarize value if role == "loss1997"
assert r(N) == 1
scalar f64 = r(mean)
display "loss_1997 = " %20.6f f64
* f65 = tot_1997; expected 3535203511.0
quietly summarize value if role == "tot1997"
assert r(N) == 1
scalar f65 = r(mean)
display "tot_1997 = " %20.6f f65
* f66 = loss_pct_1997; expected 6.7087907177630095
scalar f66 = f64/f65*100
display "loss_pct_1997 = " %20.6f f66
* f67 = direct_1997; expected 156238896.0
quietly summarize value if role == "direct1997"
assert r(N) == 1
scalar f67 = r(mean)
display "direct_1997 = " %20.6f f67
* f68 = direct_pct_1997; expected 4.419516316779308
scalar f68 = f67/f65*100
display "direct_pct_1997 = " %20.6f f68
* f69 = unacc_1997; expected 3285758217.0
quietly summarize value if role == "unacc1997"
assert r(N) == 1
scalar f69 = r(mean)
display "unacc_1997 = " %20.6f f69
* f70 = unacc_pct_1997; expected 92.94396225779263
scalar f70 = f69/f65*100
display "unacc_pct_1997 = " %20.6f f70
* f71 = sold_1997; expected 3145610428.0
quietly summarize value if role == "sold1997"
assert r(N) == 1
scalar f71 = r(mean)
display "sold_1997 = " %20.6f f71
* f72 = sold_pct_1997; expected 88.9796137114099
scalar f72 = f71/f65*100
display "sold_pct_1997 = " %20.6f f72
* f73 = loss_1998; expected 232111946.0
quietly summarize value if role == "loss1998"
assert r(N) == 1
scalar f73 = r(mean)
display "loss_1998 = " %20.6f f73
* f74 = tot_1998; expected 3659808827.0
quietly summarize value if role == "tot1998"
assert r(N) == 1
scalar f74 = r(mean)
display "tot_1998 = " %20.6f f74
* f75 = loss_pct_1998; expected 6.342187719959832
scalar f75 = f73/f74*100
display "loss_pct_1998 = " %20.6f f75
* f76 = direct_1998; expected 160865884.0
quietly summarize value if role == "direct1998"
assert r(N) == 1
scalar f76 = r(mean)
display "direct_1998 = " %20.6f f76
* f77 = direct_pct_1998; expected 4.395472321210399
scalar f77 = f76/f74*100
display "direct_pct_1998 = " %20.6f f77
* f78 = unacc_1998; expected 3410615303.0
quietly summarize value if role == "unacc1998"
assert r(N) == 1
scalar f78 = r(mean)
display "unacc_1998 = " %20.6f f78
* f79 = unacc_pct_1998; expected 93.19107811966595
scalar f79 = f78/f74*100
display "unacc_pct_1998 = " %20.6f f79
* f80 = sold_1998; expected 3264230752.0
quietly summarize value if role == "sold1998"
assert r(N) == 1
scalar f80 = r(mean)
display "sold_1998 = " %20.6f f80
* f81 = sold_pct_1998; expected 89.19129130238584
scalar f81 = f80/f74*100
display "sold_pct_1998 = " %20.6f f81
* f82 = loss_1999; expected 259840277.0
quietly summarize value if role == "loss1999"
assert r(N) == 1
scalar f82 = r(mean)
display "loss_1999 = " %20.6f f82
* f83 = tot_1999; expected 3738024552.0
quietly summarize value if role == "tot1999"
assert r(N) == 1
scalar f83 = r(mean)
display "tot_1999 = " %20.6f f83
* f84 = loss_pct_1999; expected 6.95127261432712
scalar f84 = f82/f83*100
display "loss_pct_1999 = " %20.6f f84
* f85 = direct_1999; expected 171629285.0
quietly summarize value if role == "direct1999"
assert r(N) == 1
scalar f85 = r(mean)
display "direct_1999 = " %20.6f f85
* f86 = direct_pct_1999; expected 4.591443491407008
scalar f86 = f85/f83*100
display "direct_pct_1999 = " %20.6f f86
* f87 = unacc_1999; expected 3460478786.0
quietly summarize value if role == "unacc1999"
assert r(N) == 1
scalar f87 = r(mean)
display "unacc_1999 = " %20.6f f87
* f88 = unacc_pct_1999; expected 92.57506840474065
scalar f88 = f87/f83*100
display "unacc_pct_1999 = " %20.6f f88
* f89 = sold_1999; expected 3312087081.0
quietly summarize value if role == "sold1999"
assert r(N) == 1
scalar f89 = r(mean)
display "sold_1999 = " %20.6f f89
* f90 = sold_pct_1999; expected 88.60527893611331
scalar f90 = f89/f83*100
display "sold_pct_1999 = " %20.6f f90
* f91 = loss_2000; expected 266128783.0
quietly summarize value if role == "loss2000"
assert r(N) == 1
scalar f91 = r(mean)
display "loss_2000 = " %20.6f f91
* f92 = tot_2000; expected 3850697317.0
quietly summarize value if role == "tot2000"
assert r(N) == 1
scalar f92 = r(mean)
display "tot_2000 = " %20.6f f92
* f93 = loss_pct_2000; expected 6.911184159427402
scalar f93 = f91/f92*100
display "loss_pct_2000 = " %20.6f f93
* f94 = direct_2000; expected 170942510.0
quietly summarize value if role == "direct2000"
assert r(N) == 1
scalar f94 = r(mean)
display "direct_2000 = " %20.6f f94
* f95 = direct_pct_2000; expected 4.439261150060422
scalar f95 = f94/f92*100
display "direct_pct_2000 = " %20.6f f95
* f96 = unacc_2000; expected 3566146796.0
quietly summarize value if role == "unacc2000"
assert r(N) == 1
scalar f96 = r(mean)
display "unacc_2000 = " %20.6f f96
* f97 = unacc_pct_2000; expected 92.61041578771277
scalar f97 = f96/f92*100
display "unacc_pct_2000 = " %20.6f f97
* f98 = sold_2000; expected 3421414266.0
quietly summarize value if role == "sold2000"
assert r(N) == 1
scalar f98 = r(mean)
display "sold_2000 = " %20.6f f98
* f99 = sold_pct_2000; expected 88.85181005775739
scalar f99 = f98/f92*100
display "sold_pct_2000 = " %20.6f f99
* f100 = loss_2001; expected 265553891.0
quietly summarize value if role == "loss2001"
assert r(N) == 1
scalar f100 = r(mean)
display "loss_2001 = " %20.6f f100
* f101 = tot_2001; expected 3775143903.0
quietly summarize value if role == "tot2001"
assert r(N) == 1
scalar f101 = r(mean)
display "tot_2001 = " %20.6f f101
* f102 = loss_pct_2001; expected 7.034272012491281
scalar f102 = f100/f101*100
display "loss_pct_2001 = " %20.6f f102
* f103 = direct_2001; expected 162648616.0
quietly summarize value if role == "direct2001"
assert r(N) == 1
scalar f103 = r(mean)
display "direct_2001 = " %20.6f f103
* f104 = direct_pct_2001; expected 4.3084083727443545
scalar f104 = f103/f101*100
display "direct_pct_2001 = " %20.6f f104
* f105 = unacc_2001; expected 97274567.0
quietly summarize value if role == "unacc2001"
assert r(N) == 1
scalar f105 = r(mean)
display "unacc_2001 = " %20.6f f105
* f106 = unacc_pct_2001; expected 2.5767114976120156
scalar f106 = f105/f101*100
display "unacc_pct_2001 = " %20.6f f106
* f107 = sold_2001; expected 3395679504.0
quietly summarize value if role == "sold2001"
assert r(N) == 1
scalar f107 = r(mean)
display "sold_2001 = " %20.6f f107
* f108 = sold_pct_2001; expected 89.94834610944366
scalar f108 = f107/f101*100
display "sold_pct_2001 = " %20.6f f108
* f109 = loss_2002; expected 261332291.0
quietly summarize value if role == "loss2002"
assert r(N) == 1
scalar f109 = r(mean)
display "loss_2002 = " %20.6f f109
* f110 = tot_2002; expected 3895231467.0
quietly summarize value if role == "tot2002"
assert r(N) == 1
scalar f110 = r(mean)
display "tot_2002 = " %20.6f f110
* f111 = loss_pct_2002; expected 6.709031111860239
scalar f111 = f109/f110*100
display "loss_pct_2002 = " %20.6f f111
* f112 = direct_2002; expected 166184295.0
quietly summarize value if role == "direct2002"
assert r(N) == 1
scalar f112 = r(mean)
display "direct_2002 = " %20.6f f112
* f113 = direct_pct_2002; expected 4.266352241398136
scalar f113 = f112/f110*100
display "direct_pct_2002 = " %20.6f f113
* f114 = unacc_2002; expected 133953919.0
quietly summarize value if role == "unacc2002"
assert r(N) == 1
scalar f114 = r(mean)
display "unacc_2002 = " %20.6f f114
* f115 = unacc_pct_2002; expected 3.4389206427100367
scalar f115 = f114/f110*100
display "unacc_pct_2002 = " %20.6f f115
* f116 = sold_2002; expected 3483983391.0
quietly summarize value if role == "sold2002"
assert r(N) == 1
scalar f116 = r(mean)
display "sold_2002 = " %20.6f f116
* f117 = sold_pct_2002; expected 89.44226859214783
scalar f117 = f116/f110*100
display "sold_pct_2002 = " %20.6f f117
* f118 = loss_2003; expected 256538377.0
quietly summarize value if role == "loss2003"
assert r(N) == 1
scalar f118 = r(mean)
display "loss_2003 = " %20.6f f118
* f119 = tot_2003; expected 3913579756.0
quietly summarize value if role == "tot2003"
assert r(N) == 1
scalar f119 = r(mean)
display "tot_2003 = " %20.6f f119
* f120 = loss_pct_2003; expected 6.555082379672856
scalar f120 = f118/f119*100
display "loss_pct_2003 = " %20.6f f120
* f121 = direct_2003; expected 168294528.0
quietly summarize value if role == "direct2003"
assert r(N) == 1
scalar f121 = r(mean)
display "direct_2003 = " %20.6f f121
* f122 = direct_pct_2003; expected 4.3002708132364935
scalar f122 = f121/f119*100
display "direct_pct_2003 = " %20.6f f122
* f123 = unacc_2003; expected 139163895.0
quietly summarize value if role == "unacc2003"
assert r(N) == 1
scalar f123 = r(mean)
display "unacc_2003 = " %20.6f f123
* f124 = unacc_pct_2003; expected 3.5559233151348097
scalar f124 = f123/f119*100
display "unacc_pct_2003 = " %20.6f f124
* f125 = sold_2003; expected 3493734486.0
quietly summarize value if role == "sold2003"
assert r(N) == 1
scalar f125 = r(mean)
display "sold_2003 = " %20.6f f125
* f126 = sold_pct_2003; expected 89.2720911243389
scalar f126 = f125/f119*100
display "sold_pct_2003 = " %20.6f f126
* f127 = loss_2004; expected 259925502.0
quietly summarize value if role == "loss2004"
assert r(N) == 1
scalar f127 = r(mean)
display "loss_2004 = " %20.6f f127
* f128 = tot_2004; expected 4004765326.0
quietly summarize value if role == "tot2004"
assert r(N) == 1
scalar f128 = r(mean)
display "tot_2004 = " %20.6f f128
* f129 = loss_pct_2004; expected 6.49040532568774
scalar f129 = f127/f128*100
display "loss_pct_2004 = " %20.6f f129
* f130 = direct_2004; expected 168470004.0
quietly summarize value if role == "direct2004"
assert r(N) == 1
scalar f130 = r(mean)
display "direct_2004 = " %20.6f f130
* f131 = direct_pct_2004; expected 4.20673847993659
scalar f131 = f130/f128*100
display "direct_pct_2004 = " %20.6f f131
* f132 = unacc_2004; expected 174561362.0
quietly summarize value if role == "unacc2004"
assert r(N) == 1
scalar f132 = r(mean)
display "unacc_2004 = " %20.6f f132
* f133 = unacc_pct_2004; expected 4.358841225144986
scalar f133 = f132/f128*100
display "unacc_pct_2004 = " %20.6f f133
* f134 = sold_2004; expected 3547212128.0
quietly summarize value if role == "sold2004"
assert r(N) == 1
scalar f134 = r(mean)
display "sold_2004 = " %20.6f f134
* f135 = sold_pct_2004; expected 88.5747812729639
scalar f135 = f134/f128*100
display "sold_pct_2004 = " %20.6f f135
* f136 = loss_2005; expected 244683533.0
quietly summarize value if role == "loss2005"
assert r(N) == 1
scalar f136 = r(mean)
display "loss_2005 = " %20.6f f136
* f137 = tot_2005; expected 4099352066.0
quietly summarize value if role == "tot2005"
assert r(N) == 1
scalar f137 = r(mean)
display "tot_2005 = " %20.6f f137
* f138 = loss_pct_2005; expected 5.9688343196819735
scalar f138 = f136/f137*100
display "loss_pct_2005 = " %20.6f f138
* f139 = direct_2005; expected 150015531.0
quietly summarize value if role == "direct2005"
assert r(N) == 1
scalar f139 = r(mean)
display "direct_2005 = " %20.6f f139
* f140 = direct_pct_2005; expected 3.6594937098530242
scalar f140 = f139/f137*100
display "direct_pct_2005 = " %20.6f f140
* f141 = unacc_2005; expected 174399036.0
quietly summarize value if role == "unacc2005"
assert r(N) == 1
scalar f141 = r(mean)
display "unacc_2005 = " %20.6f f141
* f142 = unacc_pct_2005; expected 4.254307343993811
scalar f142 = f141/f137*100
display "unacc_pct_2005 = " %20.6f f142
* f143 = sold_2005; expected 3660968513.0
quietly summarize value if role == "sold2005"
assert r(N) == 1
scalar f143 = r(mean)
display "sold_2005 = " %20.6f f143
* f144 = sold_pct_2005; expected 89.30602822246104
scalar f144 = f143/f137*100
display "sold_pct_2005 = " %20.6f f144
* f145 = loss_2006; expected 237953391.0
quietly summarize value if role == "loss2006"
assert r(N) == 1
scalar f145 = r(mean)
display "loss_2006 = " %20.6f f145
* f146 = tot_2006; expected 4107393536.0
quietly summarize value if role == "tot2006"
assert r(N) == 1
scalar f146 = r(mean)
display "tot_2006 = " %20.6f f146
* f147 = loss_pct_2006; expected 5.793294188015199
scalar f147 = f145/f146*100
display "loss_pct_2006 = " %20.6f f147
* f148 = direct_2006; expected 146926612.0
quietly summarize value if role == "direct2006"
assert r(N) == 1
scalar f148 = r(mean)
display "direct_2006 = " %20.6f f148
* f149 = direct_pct_2006; expected 3.5771252672098477
scalar f149 = f148/f146*100
display "direct_pct_2006 = " %20.6f f149
* f150 = unacc_2006; expected 175103046.0
quietly summarize value if role == "unacc2006"
assert r(N) == 1
scalar f150 = r(mean)
display "unacc_2006 = " %20.6f f150
* f151 = unacc_pct_2006; expected 4.263118312508344
scalar f151 = f150/f146*100
display "unacc_pct_2006 = " %20.6f f151
* f152 = sold_2006; expected 3669918840.0
quietly summarize value if role == "sold2006"
assert r(N) == 1
scalar f152 = r(mean)
display "sold_2006 = " %20.6f f152
* f153 = sold_pct_2006; expected 89.3490922609272
scalar f153 = f152/f146*100
display "sold_pct_2006 = " %20.6f f153
* f154 = loss_2007; expected 238268363.0
quietly summarize value if role == "loss2007"
assert r(N) == 1
scalar f154 = r(mean)
display "loss_2007 = " %20.6f f154
* f155 = tot_2007; expected 4208140426.0
quietly summarize value if role == "tot2007"
assert r(N) == 1
scalar f155 = r(mean)
display "tot_2007 = " %20.6f f155
* f156 = loss_pct_2007; expected 5.662082033381269
scalar f156 = f154/f155*100
display "loss_pct_2007 = " %20.6f f156
* f157 = direct_2007; expected 125670185.0
quietly summarize value if role == "direct2007"
assert r(N) == 1
scalar f157 = r(mean)
display "direct_2007 = " %20.6f f157
* f158 = direct_pct_2007; expected 2.986359110631067
scalar f158 = f157/f155*100
display "direct_pct_2007 = " %20.6f f158
* f159 = unacc_2007; expected 59497573.0
quietly summarize value if role == "unacc2007"
assert r(N) == 1
scalar f159 = r(mean)
display "unacc_2007 = " %20.6f f159
* f160 = unacc_pct_2007; expected 1.413868525688786
scalar f160 = f159/f155*100
display "unacc_pct_2007 = " %20.6f f160
* f161 = sold_2007; expected 3764560712.0
quietly summarize value if role == "sold2007"
assert r(N) == 1
scalar f161 = r(mean)
display "sold_2007 = " %20.6f f161
* f162 = sold_pct_2007; expected 89.45900875219509
scalar f162 = f161/f155*100
display "sold_pct_2007 = " %20.6f f162
* f163 = loss_2008; expected 237855382.0
quietly summarize value if role == "loss2008"
assert r(N) == 1
scalar f163 = r(mean)
display "loss_2008 = " %20.6f f163
* f164 = tot_2008; expected 4176407140.0
quietly summarize value if role == "tot2008"
assert r(N) == 1
scalar f164 = r(mean)
display "tot_2008 = " %20.6f f164
* f165 = loss_pct_2008; expected 5.695215385538297
scalar f165 = f163/f164*100
display "loss_pct_2008 = " %20.6f f165
* f166 = direct_2008; expected 132196685.0
quietly summarize value if role == "direct2008"
assert r(N) == 1
scalar f166 = r(mean)
display "direct_2008 = " %20.6f f166
* f167 = direct_pct_2008; expected 3.165320826455632
scalar f167 = f166/f164*100
display "direct_pct_2008 = " %20.6f f167
* f168 = unacc_2008; expected 48192296.0
quietly summarize value if role == "unacc2008"
assert r(N) == 1
scalar f168 = r(mean)
display "unacc_2008 = " %20.6f f168
* f169 = unacc_pct_2008; expected 1.1539175751911965
scalar f169 = f168/f164*100
display "unacc_pct_2008 = " %20.6f f169
* f170 = sold_2008; expected 3733964619.0
quietly summarize value if role == "sold2008"
assert r(N) == 1
scalar f170 = r(mean)
display "sold_2008 = " %20.6f f170
* f171 = sold_pct_2008; expected 89.40614489515502
scalar f171 = f170/f164*100
display "sold_pct_2008 = " %20.6f f171
* f172 = loss_2009; expected 228962715.0
quietly summarize value if role == "loss2009"
assert r(N) == 1
scalar f172 = r(mean)
display "loss_2009 = " %20.6f f172
* f173 = tot_2009; expected 4002521521.0
quietly summarize value if role == "tot2009"
assert r(N) == 1
scalar f173 = r(mean)
display "tot_2009 = " %20.6f f173
* f174 = loss_pct_2009; expected 5.720461808854819
scalar f174 = f172/f173*100
display "loss_pct_2009 = " %20.6f f174
* f175 = direct_2009; expected 126937958.0
quietly summarize value if role == "direct2009"
assert r(N) == 1
scalar f175 = r(mean)
display "direct_2009 = " %20.6f f175
* f176 = direct_pct_2009; expected 3.1714497307258824
scalar f176 = f175/f173*100
display "direct_pct_2009 = " %20.6f f176
* f177 = unacc_2009; expected 31687730.0
quietly summarize value if role == "unacc2009"
assert r(N) == 1
scalar f177 = r(mean)
display "unacc_2009 = " %20.6f f177
* f178 = unacc_pct_2009; expected 0.7916941816238645
scalar f178 = f177/f173*100
display "unacc_pct_2009 = " %20.6f f178
* f179 = sold_2009; expected 3596795134.0
quietly summarize value if role == "sold2009"
assert r(N) == 1
scalar f179 = r(mean)
display "sold_2009 = " %20.6f f179
* f180 = sold_pct_2009; expected 89.8632303443897
scalar f180 = f179/f173*100
display "sold_pct_2009 = " %20.6f f180
* f181 = loss_2010; expected 231965709.0
quietly summarize value if role == "loss2010"
assert r(N) == 1
scalar f181 = r(mean)
display "loss_2010 = " %20.6f f181
* f182 = tot_2010; expected 4170143085.0
quietly summarize value if role == "tot2010"
assert r(N) == 1
scalar f182 = r(mean)
display "tot_2010 = " %20.6f f182
* f183 = loss_pct_2010; expected 5.562535967515848
scalar f183 = f181/f182*100
display "loss_pct_2010 = " %20.6f f183
* f184 = direct_2010; expected 131910249.0
quietly summarize value if role == "direct2010"
assert r(N) == 1
scalar f184 = r(mean)
display "direct_2010 = " %20.6f f184
* f185 = direct_pct_2010; expected 3.163206784785899
scalar f185 = f184/f182*100
display "direct_pct_2010 = " %20.6f f185
* f186 = unacc_2010; expected 32319579.0
quietly summarize value if role == "unacc2010"
assert r(N) == 1
scalar f186 = r(mean)
display "unacc_2010 = " %20.6f f186
* f187 = unacc_pct_2010; expected 0.775023262780922
scalar f187 = f186/f182*100
display "unacc_pct_2010 = " %20.6f f187
* f188 = sold_2010; expected 3754841368.0
quietly summarize value if role == "sold2010"
assert r(N) == 1
scalar f188 = r(mean)
display "sold_2010 = " %20.6f f188
* f189 = sold_pct_2010; expected 90.04106793136572
scalar f189 = f188/f182*100
display "sold_pct_2010 = " %20.6f f189
* f190 = loss_2011; expected 231716623.0
quietly summarize value if role == "loss2011"
assert r(N) == 1
scalar f190 = r(mean)
display "loss_2011 = " %20.6f f190
* f191 = tot_2011; expected 4152440637.0
quietly summarize value if role == "tot2011"
assert r(N) == 1
scalar f191 = r(mean)
display "tot_2011 = " %20.6f f191
* f192 = loss_pct_2011; expected 5.580251308960495
scalar f192 = f190/f191*100
display "loss_pct_2011 = " %20.6f f192
* f193 = direct_2011; expected 132754037.0
quietly summarize value if role == "direct2011"
assert r(N) == 1
scalar f193 = r(mean)
display "direct_2011 = " %20.6f f193
* f194 = direct_pct_2011; expected 3.1970122779626386
scalar f194 = f193/f191*100
display "direct_pct_2011 = " %20.6f f194
* f195 = unacc_2011; expected 23075244.0
quietly summarize value if role == "unacc2011"
assert r(N) == 1
scalar f195 = r(mean)
display "unacc_2011 = " %20.6f f195
* f196 = unacc_pct_2011; expected 0.5557031639270127
scalar f196 = f195/f191*100
display "unacc_pct_2011 = " %20.6f f196
* f197 = sold_2011; expected 3749846180.0
quietly summarize value if role == "sold2011"
assert r(N) == 1
scalar f197 = r(mean)
display "sold_2011 = " %20.6f f197
* f198 = sold_pct_2011; expected 90.3046306451027
scalar f198 = f197/f191*100
display "sold_pct_2011 = " %20.6f f198
* f199 = loss_2012; expected 200079915.0
quietly summarize value if role == "loss2012"
assert r(N) == 1
scalar f199 = r(mean)
display "loss_2012 = " %20.6f f199
* f200 = tot_2012; expected 4107022336.0
quietly summarize value if role == "tot2012"
assert r(N) == 1
scalar f200 = r(mean)
display "tot_2012 = " %20.6f f200
* f201 = loss_pct_2012; expected 4.871653929081529
scalar f201 = f199/f200*100
display "loss_pct_2012 = " %20.6f f201
* f202 = direct_2012; expected 137656510.0
quietly summarize value if role == "direct2012"
assert r(N) == 1
scalar f202 = r(mean)
display "direct_2012 = " %20.6f f202
* f203 = direct_pct_2012; expected 3.351735119465394
scalar f203 = f202/f200*100
display "direct_pct_2012 = " %20.6f f203
* f204 = unacc_2012; expected 62640478.0
quietly summarize value if role == "unacc2012"
assert r(N) == 1
scalar f204 = r(mean)
display "unacc_2012 = " %20.6f f204
* f205 = unacc_pct_2012; expected 1.5252042203648732
scalar f205 = f204/f200*100
display "unacc_pct_2012 = " %20.6f f205
* f206 = sold_2012; expected 3694649786.0
quietly summarize value if role == "sold2012"
assert r(N) == 1
scalar f206 = r(mean)
display "sold_2012 = " %20.6f f206
* f207 = sold_pct_2012; expected 89.95933023335766
scalar f207 = f206/f200*100
display "sold_pct_2012 = " %20.6f f207
* f208 = loss_2013; expected 200098551.0
quietly summarize value if role == "loss2013"
assert r(N) == 1
scalar f208 = r(mean)
display "loss_2013 = " %20.6f f208
* f209 = tot_2013; expected 4135213113.0
quietly summarize value if role == "tot2013"
assert r(N) == 1
scalar f209 = r(mean)
display "tot_2013 = " %20.6f f209
* f210 = loss_pct_2013; expected 4.838893317757768
scalar f210 = f208/f209*100
display "loss_pct_2013 = " %20.6f f210
* f211 = direct_2013; expected 143461937.0
quietly summarize value if role == "direct2013"
assert r(N) == 1
scalar f211 = r(mean)
display "direct_2013 = " %20.6f f211
* f212 = direct_pct_2013; expected 3.4692755386413863
scalar f212 = f211/f209*100
display "direct_pct_2013 = " %20.6f f212
* f213 = unacc_2013; expected 55411596.0
quietly summarize value if role == "unacc2013"
assert r(N) == 1
scalar f213 = r(mean)
display "unacc_2013 = " %20.6f f213
* f214 = unacc_pct_2013; expected 1.3399937194482388
scalar f214 = f213/f209*100
display "unacc_pct_2013 = " %20.6f f214
* f215 = sold_2013; expected 3724867821.0
quietly summarize value if role == "sold2013"
assert r(N) == 1
scalar f215 = r(mean)
display "sold_2013 = " %20.6f f215
* f216 = sold_pct_2013; expected 90.07680424716239
scalar f216 = f215/f209*100
display "sold_pct_2013 = " %20.6f f216
* f217 = loss_2014; expected 196027713.0
quietly summarize value if role == "loss2014"
assert r(N) == 1
scalar f217 = r(mean)
display "loss_2014 = " %20.6f f217
* f218 = tot_2014; expected 4160074427.0
quietly summarize value if role == "tot2014"
assert r(N) == 1
scalar f218 = r(mean)
display "tot_2014 = " %20.6f f218
* f219 = loss_pct_2014; expected 4.712120334379778
scalar f219 = f217/f218*100
display "loss_pct_2014 = " %20.6f f219
* f220 = direct_2014; expected 138573884.0
quietly summarize value if role == "direct2014"
assert r(N) == 1
scalar f220 = r(mean)
display "direct_2014 = " %20.6f f220
* f221 = direct_pct_2014; expected 3.3310433847197127
scalar f221 = f220/f218*100
display "direct_pct_2014 = " %20.6f f221
* f222 = unacc_2014; expected 47474309.0
quietly summarize value if role == "unacc2014"
assert r(N) == 1
scalar f222 = r(mean)
display "unacc_2014 = " %20.6f f222
* f223 = unacc_pct_2014; expected 1.1411889338296206
scalar f223 = f222/f218*100
display "unacc_pct_2014 = " %20.6f f223
* f224 = sold_2014; expected 3764700267.0
quietly summarize value if role == "sold2014"
assert r(N) == 1
scalar f224 = r(mean)
display "sold_2014 = " %20.6f f224
* f225 = sold_pct_2014; expected 90.49598349890292
scalar f225 = f224/f218*100
display "sold_pct_2014 = " %20.6f f225
* f226 = loss_2015; expected 187519774.0
quietly summarize value if role == "loss2015"
assert r(N) == 1
scalar f226 = r(mean)
display "loss_2015 = " %20.6f f226
* f227 = tot_2015; expected 4154308094.0
quietly summarize value if role == "tot2015"
assert r(N) == 1
scalar f227 = r(mean)
display "tot_2015 = " %20.6f f227
* f228 = loss_pct_2015; expected 4.513862952794276
scalar f228 = f226/f227*100
display "loss_pct_2015 = " %20.6f f228
* f229 = direct_2015; expected 141167519.0
quietly summarize value if role == "direct2015"
assert r(N) == 1
scalar f229 = r(mean)
display "direct_2015 = " %20.6f f229
* f230 = direct_pct_2015; expected 3.3980994140488994
scalar f230 = f229/f227*100
display "direct_pct_2015 = " %20.6f f230
* f231 = unacc_2015; expected 57510877.0
quietly summarize value if role == "unacc2015"
assert r(N) == 1
scalar f231 = r(mean)
display "unacc_2015 = " %20.6f f231
* f232 = unacc_pct_2015; expected 1.3843671605161405
scalar f232 = f231/f227*100
display "unacc_pct_2015 = " %20.6f f232
* f233 = sold_2015; expected 3758992390.0
quietly summarize value if role == "sold2015"
assert r(N) == 1
scalar f233 = r(mean)
display "sold_2015 = " %20.6f f233
* f234 = sold_pct_2015; expected 90.48419869072907
scalar f234 = f233/f227*100
display "sold_pct_2015 = " %20.6f f234
* f235 = loss_2016; expected 196366940.0
quietly summarize value if role == "loss2016"
assert r(N) == 1
scalar f235 = r(mean)
display "loss_2016 = " %20.6f f235
* f236 = tot_2016; expected 4150290063.0
quietly summarize value if role == "tot2016"
assert r(N) == 1
scalar f236 = r(mean)
display "tot_2016 = " %20.6f f236
* f237 = loss_pct_2016; expected 4.731402794002738
scalar f237 = f235/f236*100
display "loss_pct_2016 = " %20.6f f237
* f238 = direct_2016; expected 139836699.0
quietly summarize value if role == "direct2016"
assert r(N) == 1
scalar f238 = r(mean)
display "direct_2016 = " %20.6f f238
* f239 = direct_pct_2016; expected 3.3693235141960245
scalar f239 = f238/f236*100
display "direct_pct_2016 = " %20.6f f239
* f240 = unacc_2016; expected 45410778.0
quietly summarize value if role == "unacc2016"
assert r(N) == 1
scalar f240 = r(mean)
display "unacc_2016 = " %20.6f f240
* f241 = unacc_pct_2016; expected 1.0941591385344094
scalar f241 = f240/f236*100
display "unacc_pct_2016 = " %20.6f f241
* f242 = sold_2016; expected 3762461630.0
quietly summarize value if role == "sold2016"
assert r(N) == 1
scalar f242 = r(mean)
display "sold_2016 = " %20.6f f242
* f243 = sold_pct_2016; expected 90.65538969293964
scalar f243 = f242/f236*100
display "sold_pct_2016 = " %20.6f f243
* f244 = loss_2017; expected 202544716.0
quietly summarize value if role == "loss2017"
assert r(N) == 1
scalar f244 = r(mean)
display "loss_2017 = " %20.6f f244
* f245 = tot_2017; expected 4101127814.0
quietly summarize value if role == "tot2017"
assert r(N) == 1
scalar f245 = r(mean)
display "tot_2017 = " %20.6f f245
* f246 = loss_pct_2017; expected 4.938756488119538
scalar f246 = f244/f245*100
display "loss_pct_2017 = " %20.6f f246
* f247 = direct_2017; expected 140959389.0
quietly summarize value if role == "direct2017"
assert r(N) == 1
scalar f247 = r(mean)
display "direct_2017 = " %20.6f f247
* f248 = direct_pct_2017; expected 3.437088415503843
scalar f248 = f247/f245*100
display "direct_pct_2017 = " %20.6f f248
* f249 = unacc_2017; expected 24896930.0
quietly summarize value if role == "unacc2017"
assert r(N) == 1
scalar f249 = r(mean)
display "unacc_2017 = " %20.6f f249
* f250 = unacc_pct_2017; expected 0.6070752029480639
scalar f250 = f249/f245*100
display "unacc_pct_2017 = " %20.6f f250
* f251 = sold_2017; expected 3723355974.0
quietly summarize value if role == "sold2017"
assert r(N) == 1
scalar f251 = r(mean)
display "sold_2017 = " %20.6f f251
* f252 = sold_pct_2017; expected 90.78858652709135
scalar f252 = f251/f245*100
display "sold_pct_2017 = " %20.6f f252
* f253 = loss_2018; expected 199047717.0
quietly summarize value if role == "loss2018"
assert r(N) == 1
scalar f253 = r(mean)
display "loss_2018 = " %20.6f f253
* f254 = tot_2018; expected 4239248290.0
quietly summarize value if role == "tot2018"
assert r(N) == 1
scalar f254 = r(mean)
display "tot_2018 = " %20.6f f254
* f255 = loss_pct_2018; expected 4.695354067124009
scalar f255 = f253/f254*100
display "loss_pct_2018 = " %20.6f f255
* f256 = direct_2018; expected 143903731.0
quietly summarize value if role == "direct2018"
assert r(N) == 1
scalar f256 = r(mean)
display "direct_2018 = " %20.6f f256
* f257 = direct_pct_2018; expected 3.394557741273512
scalar f257 = f256/f254*100
display "direct_pct_2018 = " %20.6f f257
* f258 = unacc_2018; expected 23307104.0
quietly summarize value if role == "unacc2018"
assert r(N) == 1
scalar f258 = r(mean)
display "unacc_2018 = " %20.6f f258
* f259 = unacc_pct_2018; expected 0.5497933219665225
scalar f259 = f258/f254*100
display "unacc_pct_2018 = " %20.6f f259
* f260 = sold_2018; expected 3859185261.0
quietly summarize value if role == "sold2018"
assert r(N) == 1
scalar f260 = r(mean)
display "sold_2018 = " %20.6f f260
* f261 = sold_pct_2018; expected 91.03465985003676
scalar f261 = f260/f254*100
display "sold_pct_2018 = " %20.6f f261
* f262 = loss_2019; expected 206655385.0
quietly summarize value if role == "loss2019"
assert r(N) == 1
scalar f262 = r(mean)
display "loss_2019 = " %20.6f f262
* f263 = tot_2019; expected 4189626340.0
quietly summarize value if role == "tot2019"
assert r(N) == 1
scalar f263 = r(mean)
display "tot_2019 = " %20.6f f263
* f264 = loss_pct_2019; expected 4.932549307010515
scalar f264 = f262/f263*100
display "loss_pct_2019 = " %20.6f f264
* f265 = direct_2019; expected 143270338.0
quietly summarize value if role == "direct2019"
assert r(N) == 1
scalar f265 = r(mean)
display "direct_2019 = " %20.6f f265
* f266 = direct_pct_2019; expected 3.419644769561956
scalar f266 = f265/f263*100
display "direct_pct_2019 = " %20.6f f266
* f267 = unacc_2019; expected 8542122.0
quietly summarize value if role == "unacc2019"
assert r(N) == 1
scalar f267 = r(mean)
display "unacc_2019 = " %20.6f f267
* f268 = unacc_pct_2019; expected 0.20388744262095698
scalar f268 = f267/f263*100
display "unacc_pct_2019 = " %20.6f f268
* f269 = sold_2019; expected 3811150463.0
quietly summarize value if role == "sold2019"
assert r(N) == 1
scalar f269 = r(mean)
display "sold_2019 = " %20.6f f269
* f270 = sold_pct_2019; expected 90.96635722888834
scalar f270 = f269/f263*100
display "sold_pct_2019 = " %20.6f f270
* f271 = loss_2020; expected 207053152.0
quietly summarize value if role == "loss2020"
assert r(N) == 1
scalar f271 = r(mean)
display "loss_2020 = " %20.6f f271
* f272 = tot_2020; expected 4071215709.0
quietly summarize value if role == "tot2020"
assert r(N) == 1
scalar f272 = r(mean)
display "tot_2020 = " %20.6f f272
* f273 = loss_pct_2020; expected 5.085781908884848
scalar f273 = f271/f272*100
display "loss_pct_2020 = " %20.6f f273
* f274 = direct_2020; expected 138702540.0
quietly summarize value if role == "direct2020"
assert r(N) == 1
scalar f274 = r(mean)
display "direct_2020 = " %20.6f f274
* f275 = direct_pct_2020; expected 3.4069071725523745
scalar f275 = f274/f272*100
display "direct_pct_2020 = " %20.6f f275
* f276 = unacc_2020; expected -6349143.0
quietly summarize value if role == "unacc2020"
assert r(N) == 1
scalar f276 = r(mean)
display "unacc_2020 = " %20.6f f276
* f277 = unacc_pct_2020; expected -0.1559520166412288
scalar f277 = f276/f272*100
display "unacc_pct_2020 = " %20.6f f277
* f278 = sold_2020; expected 3717674481.0
quietly summarize value if role == "sold2020"
assert r(N) == 1
scalar f278 = r(mean)
display "sold_2020 = " %20.6f f278
* f279 = sold_pct_2020; expected 91.31607722925497
scalar f279 = f278/f272*100
display "sold_pct_2020 = " %20.6f f279
* f280 = loss_2021; expected 179052976.0
quietly summarize value if role == "loss2021"
assert r(N) == 1
scalar f280 = r(mean)
display "loss_2021 = " %20.6f f280
* f281 = tot_2021; expected 4161469843.0
quietly summarize value if role == "tot2021"
assert r(N) == 1
scalar f281 = r(mean)
display "tot_2021 = " %20.6f f281
* f282 = loss_pct_2021; expected 4.302637836032494
scalar f282 = f280/f281*100
display "loss_pct_2021 = " %20.6f f282
* f283 = direct_2021; expected 138915068.0
quietly summarize value if role == "direct2021"
assert r(N) == 1
scalar f283 = r(mean)
display "direct_2021 = " %20.6f f283
* f284 = direct_pct_2021; expected 3.3381250673645697
scalar f284 = f283/f281*100
display "direct_pct_2021 = " %20.6f f284
* f285 = unacc_2021; expected 23772129.0
quietly summarize value if role == "unacc2021"
assert r(N) == 1
scalar f285 = r(mean)
display "unacc_2021 = " %20.6f f285
* f286 = unacc_pct_2021; expected 0.5712435725080899
scalar f286 = f285/f281*100
display "unacc_pct_2021 = " %20.6f f286
* f287 = sold_2021; expected 3805874253.0
quietly summarize value if role == "sold2021"
assert r(N) == 1
scalar f287 = r(mean)
display "sold_2021 = " %20.6f f287
* f288 = sold_pct_2021; expected 91.45504825420888
scalar f288 = f287/f281*100
display "sold_pct_2021 = " %20.6f f288
* f289 = loss_2022; expected 212426330.0
quietly summarize value if role == "loss2022"
assert r(N) == 1
scalar f289 = r(mean)
display "loss_2022 = " %20.6f f289
* f290 = tot_2022; expected 4287642536.0
quietly summarize value if role == "tot2022"
assert r(N) == 1
scalar f290 = r(mean)
display "tot_2022 = " %20.6f f290
* f291 = loss_pct_2022; expected 4.954385264546223
scalar f291 = f289/f290*100
display "loss_pct_2022 = " %20.6f f291
* f292 = direct_2022; expected 139725701.0
quietly summarize value if role == "direct2022"
assert r(N) == 1
scalar f292 = r(mean)
display "direct_2022 = " %20.6f f292
* f293 = direct_pct_2022; expected 3.258800140796066
scalar f293 = f292/f290*100
display "direct_pct_2022 = " %20.6f f293
* f294 = unacc_2022; expected -7436886.0
quietly summarize value if role == "unacc2022"
assert r(N) == 1
scalar f294 = r(mean)
display "unacc_2022 = " %20.6f f294
* f295 = unacc_pct_2022; expected -0.17344930081176899
scalar f295 = f294/f290*100
display "unacc_pct_2022 = " %20.6f f295
* f296 = sold_2022; expected 3927169069.0
quietly summarize value if role == "sold2022"
assert r(N) == 1
scalar f296 = r(mean)
display "sold_2022 = " %20.6f f296
* f297 = sold_pct_2022; expected 91.59273507589812
scalar f297 = f296/f290*100
display "sold_pct_2022 = " %20.6f f297
* f298 = loss_2023; expected 171579708.0
quietly summarize value if role == "loss2023"
assert r(N) == 1
scalar f298 = r(mean)
display "loss_2023 = " %20.6f f298
* f299 = tot_2023; expected 4222187880.0
quietly summarize value if role == "tot2023"
assert r(N) == 1
scalar f299 = r(mean)
display "tot_2023 = " %20.6f f299
* f300 = loss_pct_2023; expected 4.063762979680573
scalar f300 = f298/f299*100
display "loss_pct_2023 = " %20.6f f300
* f301 = direct_2023; expected 136918155.0
quietly summarize value if role == "direct2023"
assert r(N) == 1
scalar f301 = r(mean)
display "direct_2023 = " %20.6f f301
* f302 = direct_pct_2023; expected 3.24282478400748
scalar f302 = f301/f299*100
display "direct_pct_2023 = " %20.6f f302
* f303 = unacc_2023; expected 19423609.0
quietly summarize value if role == "unacc2023"
assert r(N) == 1
scalar f303 = r(mean)
display "unacc_2023 = " %20.6f f303
* f304 = unacc_pct_2023; expected 0.46003658652916224
scalar f304 = f303/f299*100
display "unacc_pct_2023 = " %20.6f f304
* f305 = sold_2023; expected 3874253362.0
quietly summarize value if role == "sold2023"
assert r(N) == 1
scalar f305 = r(mean)
display "sold_2023 = " %20.6f f305
* f306 = sold_pct_2023; expected 91.75937859970362
scalar f306 = f305/f299*100
display "sold_pct_2023 = " %20.6f f306
* f307 = loss_2024; expected 185489533.0
quietly summarize value if role == "loss2024"
assert r(N) == 1
scalar f307 = r(mean)
display "loss_2024 = " %20.6f f307
* f308 = tot_2024; expected 4341888785.0
quietly summarize value if role == "tot2024"
assert r(N) == 1
scalar f308 = r(mean)
display "tot_2024 = " %20.6f f308
* f309 = loss_pct_2024; expected 4.272093141602658
scalar f309 = f307/f308*100
display "loss_pct_2024 = " %20.6f f309
* f310 = direct_2024; expected 135040521.0
quietly summarize value if role == "direct2024"
assert r(N) == 1
scalar f310 = r(mean)
display "direct_2024 = " %20.6f f310
* f311 = direct_pct_2024; expected 3.110179179773717
scalar f311 = f310/f308*100
display "direct_pct_2024 = " %20.6f f311
* f312 = unacc_2024; expected 26539852.0
quietly summarize value if role == "unacc2024"
assert r(N) == 1
scalar f312 = r(mean)
display "unacc_2024 = " %20.6f f312
* f313 = unacc_pct_2024; expected 0.611251308225298
scalar f313 = f312/f308*100
display "unacc_pct_2024 = " %20.6f f313
* f314 = sold_2024; expected 3975381832.0
quietly summarize value if role == "sold2024"
assert r(N) == 1
scalar f314 = r(mean)
display "sold_2024 = " %20.6f f314
* f315 = sold_pct_2024; expected 91.55881296945748
scalar f315 = f314/f308*100
display "sold_pct_2024 = " %20.6f f315
