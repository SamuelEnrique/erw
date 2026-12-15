* Reprint the figures of question q232 of chain 920 from q232.csv (Stata; not run here).
* Where does the crude oil the US imports come from: does most of it come from the Middle East?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q232.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_sum_2001; expected 84520.0
quietly summarize value if role == "total2001"
scalar f1 = r(sum)
display "total_sum_2001 = " %20.6f f1
* f2 = gulf_sum_2001; expected 23926.0
quietly summarize value if role == "gulf2001"
scalar f2 = r(sum)
display "gulf_sum_2001 = " %20.6f f2
* f3 = canada_sum_2001; expected 12134.0
quietly summarize value if role == "canada2001"
scalar f3 = r(sum)
display "canada_sum_2001 = " %20.6f f3
* f4 = mexico_sum_2001; expected 12029.0
quietly summarize value if role == "mexico2001"
scalar f4 = r(sum)
display "mexico_sum_2001 = " %20.6f f4
* f5 = opec_sum_2001; expected 44331.0
quietly summarize value if role == "opec2001"
scalar f5 = r(sum)
display "opec_sum_2001 = " %20.6f f5
* f6 = saudi_sum_2001; expected 15085.0
quietly summarize value if role == "saudi2001"
scalar f6 = r(sum)
display "saudi_sum_2001 = " %20.6f f6
* f7 = iraq_sum_2001; expected 6308.0
quietly summarize value if role == "iraq2001"
scalar f7 = r(sum)
display "iraq_sum_2001 = " %20.6f f7
* f8 = venezuela_sum_2001; expected 11867.0
quietly summarize value if role == "venezuela2001"
scalar f8 = r(sum)
display "venezuela_sum_2001 = " %20.6f f8
* f9 = brazil_sum_2001; expected 120.0
quietly summarize value if role == "brazil2001"
scalar f9 = r(sum)
display "brazil_sum_2001 = " %20.6f f9
* f10 = colombia_sum_2001; expected 2417.0
quietly summarize value if role == "colombia2001"
scalar f10 = r(sum)
display "colombia_sum_2001 = " %20.6f f10
* f11 = gulf_pct_2001; expected 28.30809275911027
scalar f11 = f2/f1*100
display "gulf_pct_2001 = " %20.6f f11
* f12 = canada_pct_2001; expected 14.356365357311878
scalar f12 = f3/f1*100
display "canada_pct_2001 = " %20.6f f12
* f13 = mexico_pct_2001; expected 14.232134406057737
scalar f13 = f4/f1*100
display "mexico_pct_2001 = " %20.6f f13
* f14 = opec_pct_2001; expected 52.450307619498346
scalar f14 = f5/f1*100
display "opec_pct_2001 = " %20.6f f14
* f15 = saudi_pct_2001; expected 17.847846663511596
scalar f15 = f6/f1*100
display "saudi_pct_2001 = " %20.6f f15
* f16 = iraq_pct_2001; expected 7.463322290582111
scalar f16 = f7/f1*100
display "iraq_pct_2001 = " %20.6f f16
* f17 = venezuela_pct_2001; expected 14.04046379555135
scalar f17 = f8/f1*100
display "venezuela_pct_2001 = " %20.6f f17
* f18 = brazil_pct_2001; expected 0.14197823000473261
scalar f18 = f9/f1*100
display "brazil_pct_2001 = " %20.6f f18
* f19 = colombia_pct_2001; expected 2.859678182678656
scalar f19 = f10/f1*100
display "colombia_pct_2001 = " %20.6f f19
* f20 = total_sum_2008; expected 87918.0
quietly summarize value if role == "total2008"
scalar f20 = r(sum)
display "total_sum_2008 = " %20.6f f20
* f21 = gulf_sum_2008; expected 21474.0
quietly summarize value if role == "gulf2008"
scalar f21 = r(sum)
display "gulf_sum_2008 = " %20.6f f21
* f22 = canada_sum_2008; expected 17359.0
quietly summarize value if role == "canada2008"
scalar f22 = r(sum)
display "canada_sum_2008 = " %20.6f f22
* f23 = mexico_sum_2008; expected 10559.0
quietly summarize value if role == "mexico2008"
scalar f23 = r(sum)
display "mexico_sum_2008 = " %20.6f f23
* f24 = opec_sum_2008; expected 49293.0
quietly summarize value if role == "opec2008"
scalar f24 = r(sum)
display "opec_sum_2008 = " %20.6f f24
* f25 = saudi_sum_2008; expected 13727.0
quietly summarize value if role == "saudi2008"
scalar f25 = r(sum)
display "saudi_sum_2008 = " %20.6f f25
* f26 = iraq_sum_2008; expected 5953.0
quietly summarize value if role == "iraq2008"
scalar f26 = r(sum)
display "iraq_sum_2008 = " %20.6f f26
* f27 = venezuela_sum_2008; expected 9331.0
quietly summarize value if role == "venezuela2008"
scalar f27 = r(sum)
display "venezuela_sum_2008 = " %20.6f f27
* f28 = brazil_sum_2008; expected 1932.0
quietly summarize value if role == "brazil2008"
scalar f28 = r(sum)
display "brazil_sum_2008 = " %20.6f f28
* f29 = colombia_sum_2008; expected 1664.0
quietly summarize value if role == "colombia2008"
scalar f29 = r(sum)
display "colombia_sum_2008 = " %20.6f f29
* f30 = gulf_pct_2008; expected 24.425032416569987
scalar f30 = f21/f20*100
display "gulf_pct_2008 = " %20.6f f30
* f31 = canada_pct_2008; expected 19.744534680042765
scalar f31 = f22/f20*100
display "canada_pct_2008 = " %20.6f f31
* f32 = mexico_pct_2008; expected 12.0100548238131
scalar f32 = f23/f20*100
display "mexico_pct_2008 = " %20.6f f32
* f33 = opec_pct_2008; expected 56.06701699310721
scalar f33 = f24/f20*100
display "opec_pct_2008 = " %20.6f f33
* f34 = saudi_pct_2008; expected 15.61341249800951
scalar f34 = f25/f20*100
display "saudi_pct_2008 = " %20.6f f34
* f35 = iraq_pct_2008; expected 6.771082144725766
scalar f35 = f26/f20*100
display "iraq_pct_2008 = " %20.6f f35
* f36 = venezuela_pct_2008; expected 10.61329875565868
scalar f36 = f27/f20*100
display "venezuela_pct_2008 = " %20.6f f36
* f37 = brazil_pct_2008; expected 2.197502217975841
scalar f37 = f28/f20*100
display "brazil_pct_2008 = " %20.6f f37
* f38 = colombia_pct_2008; expected 1.8926727177597307
scalar f38 = f29/f20*100
display "colombia_pct_2008 = " %20.6f f38
* f39 = total_sum_2016; expected 70791.0
quietly summarize value if role == "total2016"
scalar f39 = r(sum)
display "total_sum_2016 = " %20.6f f39
* f40 = gulf_sum_2016; expected 15625.0
quietly summarize value if role == "gulf2016"
scalar f40 = r(sum)
display "gulf_sum_2016 = " %20.6f f40
* f41 = canada_sum_2016; expected 28616.0
quietly summarize value if role == "canada2016"
scalar f41 = r(sum)
display "canada_sum_2016 = " %20.6f f41
* f42 = mexico_sum_2016; expected 5292.0
quietly summarize value if role == "mexico2016"
scalar f42 = r(sum)
display "mexico_sum_2016 = " %20.6f f42
* f43 = opec_sum_2016; expected 28503.0
quietly summarize value if role == "opec2016"
scalar f43 = r(sum)
display "opec_sum_2016 = " %20.6f f43
* f44 = saudi_sum_2016; expected 10143.0
quietly summarize value if role == "saudi2016"
scalar f44 = r(sum)
display "saudi_sum_2016 = " %20.6f f44
* f45 = iraq_sum_2016; expected 3510.0
quietly summarize value if role == "iraq2016"
scalar f45 = r(sum)
display "iraq_sum_2016 = " %20.6f f45
* f46 = venezuela_sum_2016; expected 6659.0
quietly summarize value if role == "venezuela2016"
scalar f46 = r(sum)
display "venezuela_sum_2016 = " %20.6f f46
* f47 = brazil_sum_2016; expected 1286.0
quietly summarize value if role == "brazil2016"
scalar f47 = r(sum)
display "brazil_sum_2016 = " %20.6f f47
* f48 = colombia_sum_2016; expected 4295.0
quietly summarize value if role == "colombia2016"
scalar f48 = r(sum)
display "colombia_sum_2016 = " %20.6f f48
* f49 = gulf_pct_2016; expected 22.07201480414177
scalar f49 = f40/f39*100
display "gulf_pct_2016 = " %20.6f f49
* f50 = canada_pct_2016; expected 40.42321764066054
scalar f50 = f41/f39*100
display "canada_pct_2016 = " %20.6f f50
* f51 = mexico_pct_2016; expected 7.475526549985167
scalar f51 = f42/f39*100
display "mexico_pct_2016 = " %20.6f f51
* f52 = opec_pct_2016; expected 40.26359282959698
scalar f52 = f43/f39*100
display "opec_pct_2016 = " %20.6f f52
* f53 = saudi_pct_2016; expected 14.32809255413824
scalar f53 = f44/f39*100
display "saudi_pct_2016 = " %20.6f f53
* f54 = iraq_pct_2016; expected 4.958257405602407
scalar f54 = f45/f39*100
display "iraq_pct_2016 = " %20.6f f54
* f55 = venezuela_pct_2016; expected 9.406562981169923
scalar f55 = f46/f39*100
display "venezuela_pct_2016 = " %20.6f f55
* f56 = brazil_pct_2016; expected 1.8166151064400842
scalar f56 = f47/f39*100
display "brazil_pct_2016 = " %20.6f f56
* f57 = colombia_pct_2016; expected 6.06715542936249
scalar f57 = f48/f39*100
display "colombia_pct_2016 = " %20.6f f57
* f58 = total_sum_2026; expected 56885.0
quietly summarize value if role == "total2026"
scalar f58 = r(sum)
display "total_sum_2026 = " %20.6f f58
* f59 = gulf_sum_2026; expected 3897.0
quietly summarize value if role == "gulf2026"
scalar f59 = r(sum)
display "gulf_sum_2026 = " %20.6f f59
* f60 = canada_sum_2026; expected 36097.0
quietly summarize value if role == "canada2026"
scalar f60 = r(sum)
display "canada_sum_2026 = " %20.6f f60
* f61 = mexico_sum_2026; expected 2549.0
quietly summarize value if role == "mexico2026"
scalar f61 = r(sum)
display "mexico_sum_2026 = " %20.6f f61
* f62 = opec_sum_2026; expected 9443.0
quietly summarize value if role == "opec2026"
scalar f62 = r(sum)
display "opec_sum_2026 = " %20.6f f62
* f63 = saudi_sum_2026; expected 2296.0
quietly summarize value if role == "saudi2026"
scalar f63 = r(sum)
display "saudi_sum_2026 = " %20.6f f63
* f64 = iraq_sum_2026; expected 940.0
quietly summarize value if role == "iraq2026"
scalar f64 = r(sum)
display "iraq_sum_2026 = " %20.6f f64
* f65 = venezuela_sum_2026; expected 4373.0
quietly summarize value if role == "venezuela2026"
scalar f65 = r(sum)
display "venezuela_sum_2026 = " %20.6f f65
* f66 = brazil_sum_2026; expected 1510.0
quietly summarize value if role == "brazil2026"
scalar f66 = r(sum)
display "brazil_sum_2026 = " %20.6f f66
* f67 = colombia_sum_2026; expected 1678.0
quietly summarize value if role == "colombia2026"
scalar f67 = r(sum)
display "colombia_sum_2026 = " %20.6f f67
* f68 = gulf_pct_2026; expected 6.85066361958337
scalar f68 = f59/f58*100
display "gulf_pct_2026 = " %20.6f f68
* f69 = canada_pct_2026; expected 63.45609563153731
scalar f69 = f60/f58*100
display "canada_pct_2026 = " %20.6f f69
* f70 = mexico_pct_2026; expected 4.480970378834491
scalar f70 = f61/f58*100
display "mexico_pct_2026 = " %20.6f f70
* f71 = opec_pct_2026; expected 16.600158213940404
scalar f71 = f62/f58*100
display "opec_pct_2026 = " %20.6f f71
* f72 = saudi_pct_2026; expected 4.036213413026281
scalar f72 = f63/f58*100
display "saudi_pct_2026 = " %20.6f f72
* f73 = iraq_pct_2026; expected 1.6524567109079722
scalar f73 = f64/f58*100
display "iraq_pct_2026 = " %20.6f f73
* f74 = venezuela_pct_2026; expected 7.687439571064428
scalar f74 = f65/f58*100
display "venezuela_pct_2026 = " %20.6f f74
* f75 = brazil_pct_2026; expected 2.654478333479828
scalar f75 = f66/f58*100
display "brazil_pct_2026 = " %20.6f f75
* f76 = colombia_pct_2026; expected 2.949811022237848
scalar f76 = f67/f58*100
display "colombia_pct_2026 = " %20.6f f76
