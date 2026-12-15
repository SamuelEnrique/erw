* Reprint the figures of question q217 of chain 920 from q217.csv (Stata; not run here).
* How much of the coal the US mines is shipped abroad?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q217.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = prod_2001; expected 1127688806.0
quietly summarize value if role == "pro2001"
assert r(N) == 1
scalar f1 = r(mean)
display "prod_2001 = " %20.6f f1
* f2 = exp_2001; expected 48666038.0
quietly summarize value if role == "exp2001"
assert r(N) == 1
scalar f2 = r(mean)
display "exp_2001 = " %20.6f f2
* f3 = cons_2001; expected 1060145532.0
quietly summarize value if role == "con2001"
assert r(N) == 1
scalar f3 = r(mean)
display "cons_2001 = " %20.6f f3
* f4 = exp_share_2001; expected 4.315555651618307
scalar f4 = f2/f1*100
display "exp_share_2001 = " %20.6f f4
* f5 = prod_2002; expected 1094283061.0
quietly summarize value if role == "pro2002"
assert r(N) == 1
scalar f5 = r(mean)
display "prod_2002 = " %20.6f f5
* f6 = exp_2002; expected 39601241.0
quietly summarize value if role == "exp2002"
assert r(N) == 1
scalar f6 = r(mean)
display "exp_2002 = " %20.6f f6
* f7 = cons_2002; expected 1066354573.0
quietly summarize value if role == "con2002"
assert r(N) == 1
scalar f7 = r(mean)
display "cons_2002 = " %20.6f f7
* f8 = exp_share_2002; expected 3.6189211376269306
scalar f8 = f6/f5*100
display "exp_share_2002 = " %20.6f f8
* f9 = prod_2003; expected 1071752573.0
quietly summarize value if role == "pro2003"
assert r(N) == 1
scalar f9 = r(mean)
display "prod_2003 = " %20.6f f9
* f10 = exp_2003; expected 43013508.0
quietly summarize value if role == "exp2003"
assert r(N) == 1
scalar f10 = r(mean)
display "exp_2003 = " %20.6f f10
* f11 = cons_2003; expected 1094860843.0
quietly summarize value if role == "con2003"
assert r(N) == 1
scalar f11 = r(mean)
display "cons_2003 = " %20.6f f11
* f12 = exp_share_2003; expected 4.0133804278723195
scalar f12 = f10/f9*100
display "exp_share_2003 = " %20.6f f12
* f13 = prod_2004; expected 1112098870.0
quietly summarize value if role == "pro2004"
assert r(N) == 1
scalar f13 = r(mean)
display "prod_2004 = " %20.6f f13
* f14 = exp_2004; expected 47997895.0
quietly summarize value if role == "exp2004"
assert r(N) == 1
scalar f14 = r(mean)
display "exp_2004 = " %20.6f f14
* f15 = cons_2004; expected 1107254539.0
quietly summarize value if role == "con2004"
assert r(N) == 1
scalar f15 = r(mean)
display "cons_2004 = " %20.6f f15
* f16 = exp_share_2004; expected 4.3159737227320445
scalar f16 = f14/f13*100
display "exp_share_2004 = " %20.6f f16
* f17 = prod_2005; expected 1131498099.0
quietly summarize value if role == "pro2005"
assert r(N) == 1
scalar f17 = r(mean)
display "prod_2005 = " %20.6f f17
* f18 = exp_2005; expected 49942211.0
quietly summarize value if role == "exp2005"
assert r(N) == 1
scalar f18 = r(mean)
display "exp_2005 = " %20.6f f18
* f19 = cons_2005; expected 1125977612.0
quietly summarize value if role == "con2005"
assert r(N) == 1
scalar f19 = r(mean)
display "cons_2005 = " %20.6f f19
* f20 = exp_share_2005; expected 4.413813071726602
scalar f20 = f18/f17*100
display "exp_share_2005 = " %20.6f f20
* f21 = prod_2006; expected 1162749659.0
quietly summarize value if role == "pro2006"
assert r(N) == 1
scalar f21 = r(mean)
display "prod_2006 = " %20.6f f21
* f22 = exp_2006; expected 49647269.0
quietly summarize value if role == "exp2006"
assert r(N) == 1
scalar f22 = r(mean)
display "exp_2006 = " %20.6f f22
* f23 = cons_2006; expected 1112291765.0
quietly summarize value if role == "con2006"
assert r(N) == 1
scalar f23 = r(mean)
display "cons_2006 = " %20.6f f23
* f24 = exp_share_2006; expected 4.269815829720231
scalar f24 = f22/f21*100
display "exp_share_2006 = " %20.6f f24
* f25 = prod_2007; expected 1146635345.0
quietly summarize value if role == "pro2007"
assert r(N) == 1
scalar f25 = r(mean)
display "prod_2007 = " %20.6f f25
* f26 = exp_2007; expected 59163103.0
quietly summarize value if role == "exp2007"
assert r(N) == 1
scalar f26 = r(mean)
display "exp_2007 = " %20.6f f26
* f27 = cons_2007; expected 1127998129.0
quietly summarize value if role == "con2007"
assert r(N) == 1
scalar f27 = r(mean)
display "cons_2007 = " %20.6f f27
* f28 = exp_share_2007; expected 5.159713875730911
scalar f28 = f26/f25*100
display "exp_share_2007 = " %20.6f f28
* f29 = prod_2008; expected 1171808669.0
quietly summarize value if role == "pro2008"
assert r(N) == 1
scalar f29 = r(mean)
display "prod_2008 = " %20.6f f29
* f30 = exp_2008; expected 81519115.0
quietly summarize value if role == "exp2008"
assert r(N) == 1
scalar f30 = r(mean)
display "exp_2008 = " %20.6f f30
* f31 = cons_2008; expected 1120548443.0
quietly summarize value if role == "con2008"
assert r(N) == 1
scalar f31 = r(mean)
display "cons_2008 = " %20.6f f31
* f32 = exp_share_2008; expected 6.956691579143796
scalar f32 = f30/f29*100
display "exp_share_2008 = " %20.6f f32
* f33 = prod_2009; expected 1074923392.0
quietly summarize value if role == "pro2009"
assert r(N) == 1
scalar f33 = r(mean)
display "prod_2009 = " %20.6f f33
* f34 = exp_2009; expected 59096951.0
quietly summarize value if role == "exp2009"
assert r(N) == 1
scalar f34 = r(mean)
display "exp_2009 = " %20.6f f34
* f35 = cons_2009; expected 997477607.0
quietly summarize value if role == "con2009"
assert r(N) == 1
scalar f35 = r(mean)
display "cons_2009 = " %20.6f f35
* f36 = exp_share_2009; expected 5.497782580584124
scalar f36 = f34/f33*100
display "exp_share_2009 = " %20.6f f36
* f37 = prod_2010; expected 1084368148.0
quietly summarize value if role == "pro2010"
assert r(N) == 1
scalar f37 = r(mean)
display "prod_2010 = " %20.6f f37
* f38 = exp_2010; expected 81715675.0
quietly summarize value if role == "exp2010"
assert r(N) == 1
scalar f38 = r(mean)
display "exp_2010 = " %20.6f f38
* f39 = cons_2010; expected 1048513717.0
quietly summarize value if role == "con2010"
assert r(N) == 1
scalar f39 = r(mean)
display "cons_2010 = " %20.6f f39
* f40 = exp_share_2010; expected 7.535787098755689
scalar f40 = f38/f37*100
display "exp_share_2010 = " %20.6f f40
* f41 = prod_2011; expected 1095627536.0
quietly summarize value if role == "pro2011"
assert r(N) == 1
scalar f41 = r(mean)
display "prod_2011 = " %20.6f f41
* f42 = exp_2011; expected 105764253.0
quietly summarize value if role == "exp2011"
assert r(N) == 1
scalar f42 = r(mean)
display "exp_2011 = " %20.6f f42
* f43 = cons_2011; expected 1002948167.0
quietly summarize value if role == "con2011"
assert r(N) == 1
scalar f43 = r(mean)
display "cons_2011 = " %20.6f f43
* f44 = exp_share_2011; expected 9.653303657019443
scalar f44 = f42/f41*100
display "exp_share_2011 = " %20.6f f44
* f45 = prod_2012; expected 1016458418.0
quietly summarize value if role == "pro2012"
assert r(N) == 1
scalar f45 = r(mean)
display "prod_2012 = " %20.6f f45
* f46 = exp_2012; expected 124585903.0
quietly summarize value if role == "exp2012"
assert r(N) == 1
scalar f46 = r(mean)
display "exp_2012 = " %20.6f f46
* f47 = cons_2012; expected 889185120.9999999
quietly summarize value if role == "con2012"
assert r(N) == 1
scalar f47 = r(mean)
display "cons_2012 = " %20.6f f47
* f48 = exp_share_2012; expected 12.256861746015861
scalar f48 = f46/f45*100
display "exp_share_2012 = " %20.6f f48
* f49 = prod_2013; expected 984841779.0
quietly summarize value if role == "pro2013"
assert r(N) == 1
scalar f49 = r(mean)
display "prod_2013 = " %20.6f f49
* f50 = exp_2013; expected 117659268.0
quietly summarize value if role == "exp2013"
assert r(N) == 1
scalar f50 = r(mean)
display "exp_2013 = " %20.6f f50
* f51 = cons_2013; expected 924441815.0000048
quietly summarize value if role == "con2013"
assert r(N) == 1
scalar f51 = r(mean)
display "cons_2013 = " %20.6f f51
* f52 = exp_share_2013; expected 11.947022405920901
scalar f52 = f50/f49*100
display "exp_share_2013 = " %20.6f f52
* f53 = prod_2014; expected 1000049043.110059
quietly summarize value if role == "pro2014"
assert r(N) == 1
scalar f53 = r(mean)
display "prod_2014 = " %20.6f f53
* f54 = exp_2014; expected 97257223.74442254
quietly summarize value if role == "exp2014"
assert r(N) == 1
scalar f54 = r(mean)
display "exp_2014 = " %20.6f f54
* f55 = cons_2014; expected 917731478.0
quietly summarize value if role == "con2014"
assert r(N) == 1
scalar f55 = r(mean)
display "cons_2014 = " %20.6f f55
* f56 = exp_share_2014; expected 9.72524541816086
scalar f56 = f54/f53*100
display "exp_share_2014 = " %20.6f f56
* f57 = prod_2015; expected 896940563.0
quietly summarize value if role == "pro2015"
assert r(N) == 1
scalar f57 = r(mean)
display "prod_2015 = " %20.6f f57
* f58 = exp_2015; expected 73957584.83000001
quietly summarize value if role == "exp2015"
assert r(N) == 1
scalar f58 = r(mean)
display "exp_2015 = " %20.6f f58
* f59 = cons_2015; expected 798114680.0
quietly summarize value if role == "con2015"
assert r(N) == 1
scalar f59 = r(mean)
display "cons_2015 = " %20.6f f59
* f60 = exp_share_2015; expected 8.245539100454309
scalar f60 = f58/f57*100
display "exp_share_2015 = " %20.6f f60
* f61 = prod_2016; expected 728364497.999996
quietly summarize value if role == "pro2016"
assert r(N) == 1
scalar f61 = r(mean)
display "prod_2016 = " %20.6f f61
* f62 = exp_2016; expected 60271000.0
quietly summarize value if role == "exp2016"
assert r(N) == 1
scalar f62 = r(mean)
display "exp_2016 = " %20.6f f62
* f63 = cons_2016; expected 731070689.9999973
quietly summarize value if role == "con2016"
assert r(N) == 1
scalar f63 = r(mean)
display "cons_2016 = " %20.6f f63
* f64 = exp_share_2016; expected 8.274840435729246
scalar f64 = f62/f61*100
display "exp_share_2016 = " %20.6f f64
* f65 = prod_2017; expected 774609357.0
quietly summarize value if role == "pro2017"
assert r(N) == 1
scalar f65 = r(mean)
display "prod_2017 = " %20.6f f65
* f66 = exp_2017; expected 96945000.0
quietly summarize value if role == "exp2017"
assert r(N) == 1
scalar f66 = r(mean)
display "exp_2017 = " %20.6f f66
* f67 = cons_2017; expected 716855684.0
quietly summarize value if role == "con2017"
assert r(N) == 1
scalar f67 = r(mean)
display "cons_2017 = " %20.6f f67
* f68 = exp_share_2017; expected 12.515340684168885
scalar f68 = f66/f65*100
display "exp_share_2017 = " %20.6f f68
* f69 = prod_2018; expected 756167095.0
quietly summarize value if role == "pro2018"
assert r(N) == 1
scalar f69 = r(mean)
display "prod_2018 = " %20.6f f69
* f70 = exp_2018; expected 116244000.0
quietly summarize value if role == "exp2018"
assert r(N) == 1
scalar f70 = r(mean)
display "exp_2018 = " %20.6f f70
* f71 = cons_2018; expected 688105000.0000013
quietly summarize value if role == "con2018"
assert r(N) == 1
scalar f71 = r(mean)
display "cons_2018 = " %20.6f f71
* f72 = exp_share_2018; expected 15.372792702649935
scalar f72 = f70/f69*100
display "exp_share_2018 = " %20.6f f72
* f73 = prod_2019; expected 706307337.12
quietly summarize value if role == "pro2019"
assert r(N) == 1
scalar f73 = r(mean)
display "prod_2019 = " %20.6f f73
* f74 = exp_2019; expected 93764693.22
quietly summarize value if role == "exp2019"
assert r(N) == 1
scalar f74 = r(mean)
display "exp_2019 = " %20.6f f74
* f75 = cons_2019; expected 586543000.0
quietly summarize value if role == "con2019"
assert r(N) == 1
scalar f75 = r(mean)
display "cons_2019 = " %20.6f f75
* f76 = exp_share_2019; expected 13.275338976702376
scalar f76 = f74/f73*100
display "exp_share_2019 = " %20.6f f76
* f77 = prod_2020; expected 535434000.0
quietly summarize value if role == "pro2020"
assert r(N) == 1
scalar f77 = r(mean)
display "prod_2020 = " %20.6f f77
* f78 = exp_2020; expected 69067000.0
quietly summarize value if role == "exp2020"
assert r(N) == 1
scalar f78 = r(mean)
display "exp_2020 = " %20.6f f78
* f79 = cons_2020; expected 476693000.0
quietly summarize value if role == "con2020"
assert r(N) == 1
scalar f79 = r(mean)
display "cons_2020 = " %20.6f f79
* f80 = exp_share_2020; expected 12.89925555717418
scalar f80 = f78/f77*100
display "exp_share_2020 = " %20.6f f80
* f81 = prod_2021; expected 577431278.0
quietly summarize value if role == "pro2021"
assert r(N) == 1
scalar f81 = r(mean)
display "prod_2021 = " %20.6f f81
* f82 = exp_2021; expected 85115000.0000006
quietly summarize value if role == "exp2021"
assert r(N) == 1
scalar f82 = r(mean)
display "exp_2021 = " %20.6f f82
* f83 = cons_2021; expected 545679000.000001
quietly summarize value if role == "con2021"
assert r(N) == 1
scalar f83 = r(mean)
display "cons_2021 = " %20.6f f83
* f84 = exp_share_2021; expected 14.740282219350195
scalar f84 = f82/f81*100
display "exp_share_2021 = " %20.6f f84
* f85 = prod_2022; expected 594155282.0
quietly summarize value if role == "pro2022"
assert r(N) == 1
scalar f85 = r(mean)
display "prod_2022 = " %20.6f f85
* f86 = exp_2022; expected 85955999.99999928
quietly summarize value if role == "exp2022"
assert r(N) == 1
scalar f86 = r(mean)
display "exp_2022 = " %20.6f f86
* f87 = cons_2022; expected 515534000.0000032
quietly summarize value if role == "con2022"
assert r(N) == 1
scalar f87 = r(mean)
display "cons_2022 = " %20.6f f87
* f88 = exp_share_2022; expected 14.466925163176331
scalar f88 = f86/f85*100
display "exp_share_2022 = " %20.6f f88
* f89 = prod_2023; expected 577954017.0
quietly summarize value if role == "pro2023"
assert r(N) == 1
scalar f89 = r(mean)
display "prod_2023 = " %20.6f f89
* f90 = exp_2023; expected 100208000.00000004
quietly summarize value if role == "exp2023"
assert r(N) == 1
scalar f90 = r(mean)
display "exp_2023 = " %20.6f f90
* f91 = cons_2023; expected 425894999.9999971
quietly summarize value if role == "con2023"
assert r(N) == 1
scalar f91 = r(mean)
display "cons_2023 = " %20.6f f91
* f92 = exp_share_2023; expected 17.33840358444988
scalar f92 = f90/f89*100
display "exp_share_2023 = " %20.6f f92
* f93 = prod_2024; expected 512540324.0
quietly summarize value if role == "pro2024"
assert r(N) == 1
scalar f93 = r(mean)
display "prod_2024 = " %20.6f f93
* f94 = exp_2024; expected 108325999.99999993
quietly summarize value if role == "exp2024"
assert r(N) == 1
scalar f94 = r(mean)
display "exp_2024 = " %20.6f f94
* f95 = cons_2024; expected 410939000.0000043
quietly summarize value if role == "con2024"
assert r(N) == 1
scalar f95 = r(mean)
display "cons_2024 = " %20.6f f95
* f96 = exp_share_2024; expected 21.13511755613592
scalar f96 = f94/f93*100
display "exp_share_2024 = " %20.6f f96
* f97 = met_exp; expected 56586399.214433
quietly summarize value if role == "met_exp"
assert r(N) == 1
scalar f97 = r(mean)
display "met_exp = " %20.6f f97
* f98 = met_share_of_exp; expected 52.23713532709879
scalar f98 = f97/f94*100
display "met_share_of_exp = " %20.6f f98
* f99 = exp_over_cons_2024; expected 0.2636060339855764
scalar f99 = f94/f95
display "exp_over_cons_2024 = " %20.6f f99
* f100 = prod_pct; expected -54.549489072431214
scalar f100 = (f93/f1-1)*100
display "prod_pct = " %20.6f f100
