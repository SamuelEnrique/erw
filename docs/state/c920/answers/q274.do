* Reprint the figures of question q274 of chain 920 from q274.csv (Stata; not run here).
* How much natural gas do American homes burn for each American, against 2001?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q274.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mmcf_2001; expected 4771340.0
quietly summarize value if role == "g2001"
scalar f1 = r(sum)
display "mmcf_2001 = " %20.6f f1
* f2 = pop_2001; expected 284969000.0
quietly summarize value if role == "pop2001"
assert r(N) == 1
scalar f2 = r(mean)
display "pop_2001 = " %20.6f f2
* f3 = cf_2001; expected 4771340000000.0
scalar f3 = f1*1000000.0
display "cf_2001 = " %20.6f f3
* f4 = cf_pp_2001; expected 16743.3650677793
scalar f4 = f3/f2
display "cf_pp_2001 = " %20.6f f4
* f5 = mmcf_2002; expected 4888818.0
quietly summarize value if role == "g2002"
scalar f5 = r(sum)
display "mmcf_2002 = " %20.6f f5
* f6 = pop_2002; expected 287625000.0
quietly summarize value if role == "pop2002"
assert r(N) == 1
scalar f6 = r(mean)
display "pop_2002 = " %20.6f f6
* f7 = cf_2002; expected 4888818000000.0
scalar f7 = f5*1000000.0
display "cf_2002 = " %20.6f f7
* f8 = cf_pp_2002; expected 16997.194263363755
scalar f8 = f7/f6
display "cf_pp_2002 = " %20.6f f8
* f9 = mmcf_2003; expected 5079351.0
quietly summarize value if role == "g2003"
scalar f9 = r(sum)
display "mmcf_2003 = " %20.6f f9
* f10 = pop_2003; expected 290108000.0
quietly summarize value if role == "pop2003"
assert r(N) == 1
scalar f10 = r(mean)
display "pop_2003 = " %20.6f f10
* f11 = cf_2003; expected 5079351000000.0
scalar f11 = f9*1000000.0
display "cf_2003 = " %20.6f f11
* f12 = cf_pp_2003; expected 17508.48304769258
scalar f12 = f11/f10
display "cf_pp_2003 = " %20.6f f12
* f13 = mmcf_2004; expected 4868797.0
quietly summarize value if role == "g2004"
scalar f13 = r(sum)
display "mmcf_2004 = " %20.6f f13
* f14 = pop_2004; expected 292805000.0
quietly summarize value if role == "pop2004"
assert r(N) == 1
scalar f14 = r(mean)
display "pop_2004 = " %20.6f f14
* f15 = cf_2004; expected 4868797000000.0
scalar f15 = f13*1000000.0
display "cf_2004 = " %20.6f f15
* f16 = cf_pp_2004; expected 16628.121104489335
scalar f16 = f15/f14
display "cf_pp_2004 = " %20.6f f16
* f17 = mmcf_2005; expected 4826775.0
quietly summarize value if role == "g2005"
scalar f17 = r(sum)
display "mmcf_2005 = " %20.6f f17
* f18 = pop_2005; expected 295517000.0
quietly summarize value if role == "pop2005"
assert r(N) == 1
scalar f18 = r(mean)
display "pop_2005 = " %20.6f f18
* f19 = cf_2005; expected 4826775000000.0
scalar f19 = f17*1000000.0
display "cf_2005 = " %20.6f f19
* f20 = cf_pp_2005; expected 16333.324309599786
scalar f20 = f19/f18
display "cf_pp_2005 = " %20.6f f20
* f21 = mmcf_2006; expected 4368467.0
quietly summarize value if role == "g2006"
scalar f21 = r(sum)
display "mmcf_2006 = " %20.6f f21
* f22 = pop_2006; expected 298380000.0
quietly summarize value if role == "pop2006"
assert r(N) == 1
scalar f22 = r(mean)
display "pop_2006 = " %20.6f f22
* f23 = cf_2006; expected 4368467000000.0
scalar f23 = f21*1000000.0
display "cf_2006 = " %20.6f f23
* f24 = cf_pp_2006; expected 14640.615993029023
scalar f24 = f23/f22
display "cf_pp_2006 = " %20.6f f24
* f25 = mmcf_2007; expected 4722358.0
quietly summarize value if role == "g2007"
scalar f25 = r(sum)
display "mmcf_2007 = " %20.6f f25
* f26 = pop_2007; expected 301231000.0
quietly summarize value if role == "pop2007"
assert r(N) == 1
scalar f26 = r(mean)
display "pop_2007 = " %20.6f f26
* f27 = cf_2007; expected 4722358000000.0
scalar f27 = f25*1000000.0
display "cf_2007 = " %20.6f f27
* f28 = cf_pp_2007; expected 15676.865926813642
scalar f28 = f27/f26
display "cf_pp_2007 = " %20.6f f28
* f29 = mmcf_2008; expected 4892277.0
quietly summarize value if role == "g2008"
scalar f29 = r(sum)
display "mmcf_2008 = " %20.6f f29
* f30 = pop_2008; expected 304094000.0
quietly summarize value if role == "pop2008"
assert r(N) == 1
scalar f30 = r(mean)
display "pop_2008 = " %20.6f f30
* f31 = cf_2008; expected 4892277000000.0
scalar f31 = f29*1000000.0
display "cf_2008 = " %20.6f f31
* f32 = cf_pp_2008; expected 16088.041855478898
scalar f32 = f31/f30
display "cf_pp_2008 = " %20.6f f32
* f33 = mmcf_2009; expected 4778907.0
quietly summarize value if role == "g2009"
scalar f33 = r(sum)
display "mmcf_2009 = " %20.6f f33
* f34 = pop_2009; expected 306772000.0
quietly summarize value if role == "pop2009"
assert r(N) == 1
scalar f34 = r(mean)
display "pop_2009 = " %20.6f f34
* f35 = cf_2009; expected 4778907000000.0
scalar f35 = f33*1000000.0
display "cf_2009 = " %20.6f f35
* f36 = cf_pp_2009; expected 15578.041672642876
scalar f36 = f35/f34
display "cf_pp_2009 = " %20.6f f36
* f37 = mmcf_2010; expected 4782411.0
quietly summarize value if role == "g2010"
scalar f37 = r(sum)
display "mmcf_2010 = " %20.6f f37
* f38 = pop_2010; expected 309327000.0
quietly summarize value if role == "pop2010"
assert r(N) == 1
scalar f38 = r(mean)
display "pop_2010 = " %20.6f f38
* f39 = cf_2010; expected 4782411000000.0
scalar f39 = f37*1000000.0
display "cf_2010 = " %20.6f f39
* f40 = cf_pp_2010; expected 15460.696932372537
scalar f40 = f39/f38
display "cf_pp_2010 = " %20.6f f40
* f41 = mmcf_2011; expected 4713779.0
quietly summarize value if role == "g2011"
scalar f41 = r(sum)
display "mmcf_2011 = " %20.6f f41
* f42 = pop_2011; expected 311583000.0
quietly summarize value if role == "pop2011"
assert r(N) == 1
scalar f42 = r(mean)
display "pop_2011 = " %20.6f f42
* f43 = cf_2011; expected 4713779000000.0
scalar f43 = f41*1000000.0
display "cf_2011 = " %20.6f f43
* f44 = cf_pp_2011; expected 15128.485828816078
scalar f44 = f43/f42
display "cf_pp_2011 = " %20.6f f44
* f45 = mmcf_2012; expected 4149519.0
quietly summarize value if role == "g2012"
scalar f45 = r(sum)
display "mmcf_2012 = " %20.6f f45
* f46 = pop_2012; expected 313878000.0
quietly summarize value if role == "pop2012"
assert r(N) == 1
scalar f46 = r(mean)
display "pop_2012 = " %20.6f f46
* f47 = cf_2012; expected 4149519000000.0
scalar f47 = f45*1000000.0
display "cf_2012 = " %20.6f f47
* f48 = cf_pp_2012; expected 13220.165159711734
scalar f48 = f47/f46
display "cf_pp_2012 = " %20.6f f48
* f49 = mmcf_2013; expected 4897371.0
quietly summarize value if role == "g2013"
scalar f49 = r(sum)
display "mmcf_2013 = " %20.6f f49
* f50 = pop_2013; expected 316060000.0
quietly summarize value if role == "pop2013"
assert r(N) == 1
scalar f50 = r(mean)
display "pop_2013 = " %20.6f f50
* f51 = cf_2013; expected 4897371000000.0
scalar f51 = f49*1000000.0
display "cf_2013 = " %20.6f f51
* f52 = cf_pp_2013; expected 15495.06739226729
scalar f52 = f51/f50
display "cf_pp_2013 = " %20.6f f52
* f53 = mmcf_2014; expected 5087471.0
quietly summarize value if role == "g2014"
scalar f53 = r(sum)
display "mmcf_2014 = " %20.6f f53
* f54 = pop_2014; expected 318386000.0
quietly summarize value if role == "pop2014"
assert r(N) == 1
scalar f54 = r(mean)
display "pop_2014 = " %20.6f f54
* f55 = cf_2014; expected 5087471000000.0
scalar f55 = f53*1000000.0
display "cf_2014 = " %20.6f f55
* f56 = cf_pp_2014; expected 15978.940656938434
scalar f56 = f55/f54
display "cf_pp_2014 = " %20.6f f56
* f57 = mmcf_2015; expected 4612887.0
quietly summarize value if role == "g2015"
scalar f57 = r(sum)
display "mmcf_2015 = " %20.6f f57
* f58 = pop_2015; expected 320739000.0
quietly summarize value if role == "pop2015"
assert r(N) == 1
scalar f58 = r(mean)
display "pop_2015 = " %20.6f f58
* f59 = cf_2015; expected 4612887000000.0
scalar f59 = f57*1000000.0
display "cf_2015 = " %20.6f f59
* f60 = cf_pp_2015; expected 14382.05830909244
scalar f60 = f59/f58
display "cf_pp_2015 = " %20.6f f60
* f61 = mmcf_2016; expected 4346587.0
quietly summarize value if role == "g2016"
scalar f61 = r(sum)
display "mmcf_2016 = " %20.6f f61
* f62 = pop_2016; expected 323072000.0
quietly summarize value if role == "pop2016"
assert r(N) == 1
scalar f62 = r(mean)
display "pop_2016 = " %20.6f f62
* f63 = cf_2016; expected 4346587000000.0
scalar f63 = f61*1000000.0
display "cf_2016 = " %20.6f f63
* f64 = cf_pp_2016; expected 13453.926678882726
scalar f64 = f63/f62
display "cf_pp_2016 = " %20.6f f64
* f65 = mmcf_2017; expected 4413323.0
quietly summarize value if role == "g2017"
scalar f65 = r(sum)
display "mmcf_2017 = " %20.6f f65
* f66 = pop_2017; expected 325122000.0
quietly summarize value if role == "pop2017"
assert r(N) == 1
scalar f66 = r(mean)
display "pop_2017 = " %20.6f f66
* f67 = cf_2017; expected 4413323000000.0
scalar f67 = f65*1000000.0
display "cf_2017 = " %20.6f f67
* f68 = cf_pp_2017; expected 13574.359778790731
scalar f68 = f67/f66
display "cf_pp_2017 = " %20.6f f68
* f69 = mmcf_2018; expected 4997554.0
quietly summarize value if role == "g2018"
scalar f69 = r(sum)
display "mmcf_2018 = " %20.6f f69
* f70 = pop_2018; expected 326838000.0
quietly summarize value if role == "pop2018"
assert r(N) == 1
scalar f70 = r(mean)
display "pop_2018 = " %20.6f f70
* f71 = cf_2018; expected 4997554000000.0
scalar f71 = f69*1000000.0
display "cf_2018 = " %20.6f f71
* f72 = cf_pp_2018; expected 15290.614922377446
scalar f72 = f71/f70
display "cf_pp_2018 = " %20.6f f72
* f73 = mmcf_2019; expected 5018519.0
quietly summarize value if role == "g2019"
scalar f73 = r(sum)
display "mmcf_2019 = " %20.6f f73
* f74 = pop_2019; expected 328330000.0
quietly summarize value if role == "pop2019"
assert r(N) == 1
scalar f74 = r(mean)
display "pop_2019 = " %20.6f f74
* f75 = cf_2019; expected 5018519000000.0
scalar f75 = f73*1000000.0
display "cf_2019 = " %20.6f f75
* f76 = cf_pp_2019; expected 15284.984619133189
scalar f76 = f75/f74
display "cf_pp_2019 = " %20.6f f76
* f77 = mmcf_2020; expected 4674457.0
quietly summarize value if role == "g2020"
scalar f77 = r(sum)
display "mmcf_2020 = " %20.6f f77
* f78 = pop_2020; expected 331578000.0
quietly summarize value if role == "pop2020"
assert r(N) == 1
scalar f78 = r(mean)
display "pop_2020 = " %20.6f f78
* f79 = cf_2020; expected 4674457000000.0
scalar f79 = f77*1000000.0
display "cf_2020 = " %20.6f f79
* f80 = cf_pp_2020; expected 14097.609009041613
scalar f80 = f79/f78
display "cf_pp_2020 = " %20.6f f80
* f81 = mmcf_2021; expected 4716660.0
quietly summarize value if role == "g2021"
scalar f81 = r(sum)
display "mmcf_2021 = " %20.6f f81
* f82 = pop_2021; expected 332100000.0
quietly summarize value if role == "pop2021"
assert r(N) == 1
scalar f82 = r(mean)
display "pop_2021 = " %20.6f f82
* f83 = cf_2021; expected 4716660000000.0
scalar f83 = f81*1000000.0
display "cf_2021 = " %20.6f f83
* f84 = cf_pp_2021; expected 14202.52935862692
scalar f84 = f83/f82
display "cf_pp_2021 = " %20.6f f84
* f85 = mmcf_2022; expected 4964255.0
quietly summarize value if role == "g2022"
scalar f85 = r(sum)
display "mmcf_2022 = " %20.6f f85
* f86 = pop_2022; expected 333996000.0
quietly summarize value if role == "pop2022"
assert r(N) == 1
scalar f86 = r(mean)
display "pop_2022 = " %20.6f f86
* f87 = cf_2022; expected 4964255000000.0
scalar f87 = f85*1000000.0
display "cf_2022 = " %20.6f f87
* f88 = cf_pp_2022; expected 14863.21692475359
scalar f88 = f87/f86
display "cf_pp_2022 = " %20.6f f88
* f89 = mmcf_2023; expected 4524344.0
quietly summarize value if role == "g2023"
scalar f89 = r(sum)
display "mmcf_2023 = " %20.6f f89
* f90 = pop_2023; expected 336755000.0
quietly summarize value if role == "pop2023"
assert r(N) == 1
scalar f90 = r(mean)
display "pop_2023 = " %20.6f f90
* f91 = cf_2023; expected 4524344000000.0
scalar f91 = f89*1000000.0
display "cf_2023 = " %20.6f f91
* f92 = cf_pp_2023; expected 13435.120488188742
scalar f92 = f91/f90
display "cf_pp_2023 = " %20.6f f92
* f93 = mmcf_2024; expected 4389002.0
quietly summarize value if role == "g2024"
scalar f93 = r(sum)
display "mmcf_2024 = " %20.6f f93
* f94 = pop_2024; expected 340004000.0
quietly summarize value if role == "pop2024"
assert r(N) == 1
scalar f94 = r(mean)
display "pop_2024 = " %20.6f f94
* f95 = cf_2024; expected 4389002000000.0
scalar f95 = f93*1000000.0
display "cf_2024 = " %20.6f f95
* f96 = cf_pp_2024; expected 12908.67754497006
scalar f96 = f95/f94
display "cf_pp_2024 = " %20.6f f96
* f97 = cf_pp_pct; expected -22.902728975244415
scalar f97 = (f96/f4-1)*100
display "cf_pp_pct = " %20.6f f97
* f98 = mmcf_pct; expected -8.01322060469386
scalar f98 = (f93/f1-1)*100
display "mmcf_pct = " %20.6f f98
* f99 = pop_pct; expected 19.312626987496895
scalar f99 = (f94/f2-1)*100
display "pop_pct = " %20.6f f99
