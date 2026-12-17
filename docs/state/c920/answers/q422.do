* Reprint the figures of question q422 of chain 920 from q422.csv (Stata; not run here).
* How much more electricity does Norway use in January than in July?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q422.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jan_1993; expected 11300491.0
quietly summarize value if role == "jan1993"
assert r(N) == 1
scalar f1 = r(mean)
display "jan_1993 = " %20.6f f1
* f2 = jul_1993; expected 6761597.0
quietly summarize value if role == "jul1993"
assert r(N) == 1
scalar f2 = r(mean)
display "jul_1993 = " %20.6f f2
* f3 = ratio_1993; expected 1.6712754398110388
scalar f3 = f1/f2
display "ratio_1993 = " %20.6f f3
* f4 = jan_1994; expected 12302806.0
quietly summarize value if role == "jan1994"
assert r(N) == 1
scalar f4 = r(mean)
display "jan_1994 = " %20.6f f4
* f5 = jul_1994; expected 7006348.0
quietly summarize value if role == "jul1994"
assert r(N) == 1
scalar f5 = r(mean)
display "jul_1994 = " %20.6f f5
* f6 = ratio_1994; expected 1.7559513172911194
scalar f6 = f4/f5
display "ratio_1994 = " %20.6f f6
* f7 = jan_1995; expected 11803037.0
quietly summarize value if role == "jan1995"
assert r(N) == 1
scalar f7 = r(mean)
display "jan_1995 = " %20.6f f7
* f8 = jul_1995; expected 7326794.0
quietly summarize value if role == "jul1995"
assert r(N) == 1
scalar f8 = r(mean)
display "jul_1995 = " %20.6f f8
* f9 = ratio_1995; expected 1.6109415659837032
scalar f9 = f7/f8
display "ratio_1995 = " %20.6f f9
* f10 = jan_1996; expected 12755692.0
quietly summarize value if role == "jan1996"
assert r(N) == 1
scalar f10 = r(mean)
display "jan_1996 = " %20.6f f10
* f11 = jul_1996; expected 6999842.0
quietly summarize value if role == "jul1996"
assert r(N) == 1
scalar f11 = r(mean)
display "jul_1996 = " %20.6f f11
* f12 = ratio_1996; expected 1.8222828458128055
scalar f12 = f10/f11
display "ratio_1996 = " %20.6f f12
* f13 = jan_1997; expected 11580641.0
quietly summarize value if role == "jan1997"
assert r(N) == 1
scalar f13 = r(mean)
display "jan_1997 = " %20.6f f13
* f14 = jul_1997; expected 7195964.0
quietly summarize value if role == "jul1997"
assert r(N) == 1
scalar f14 = r(mean)
display "jul_1997 = " %20.6f f14
* f15 = ratio_1997; expected 1.6093244768873218
scalar f15 = f13/f14
display "ratio_1997 = " %20.6f f15
* f16 = jan_1998; expected 12243071.0
quietly summarize value if role == "jan1998"
assert r(N) == 1
scalar f16 = r(mean)
display "jan_1998 = " %20.6f f16
* f17 = jul_1998; expected 7761046.0
quietly summarize value if role == "jul1998"
assert r(N) == 1
scalar f17 = r(mean)
display "jul_1998 = " %20.6f f17
* f18 = ratio_1998; expected 1.5775026974456794
scalar f18 = f16/f17
display "ratio_1998 = " %20.6f f18
* f19 = jan_1999; expected 12551308.0
quietly summarize value if role == "jan1999"
assert r(N) == 1
scalar f19 = r(mean)
display "jan_1999 = " %20.6f f19
* f20 = jul_1999; expected 7593514.0
quietly summarize value if role == "jul1999"
assert r(N) == 1
scalar f20 = r(mean)
display "jul_1999 = " %20.6f f20
* f21 = ratio_1999; expected 1.6528985131258072
scalar f21 = f19/f20
display "ratio_1999 = " %20.6f f21
* f22 = jan_2000; expected 12757489.0
quietly summarize value if role == "jan2000"
assert r(N) == 1
scalar f22 = r(mean)
display "jan_2000 = " %20.6f f22
* f23 = jul_2000; expected 8038785.0
quietly summarize value if role == "jul2000"
assert r(N) == 1
scalar f23 = r(mean)
display "jul_2000 = " %20.6f f23
* f24 = ratio_2000; expected 1.586992188496147
scalar f24 = f22/f23
display "ratio_2000 = " %20.6f f24
* f25 = jan_2001; expected 13610585.0
quietly summarize value if role == "jan2001"
assert r(N) == 1
scalar f25 = r(mean)
display "jan_2001 = " %20.6f f25
* f26 = jul_2001; expected 7606265.0
quietly summarize value if role == "jul2001"
assert r(N) == 1
scalar f26 = r(mean)
display "jul_2001 = " %20.6f f26
* f27 = ratio_2001; expected 1.789391376713801
scalar f27 = f25/f26
display "ratio_2001 = " %20.6f f27
* f28 = jan_2002; expected 12967012.0
quietly summarize value if role == "jan2002"
assert r(N) == 1
scalar f28 = r(mean)
display "jan_2002 = " %20.6f f28
* f29 = jul_2002; expected 7330356.0
quietly summarize value if role == "jul2002"
assert r(N) == 1
scalar f29 = r(mean)
display "jul_2002 = " %20.6f f29
* f30 = ratio_2002; expected 1.7689471016141645
scalar f30 = f28/f29
display "ratio_2002 = " %20.6f f30
* f31 = jan_2003; expected 11917925.0
quietly summarize value if role == "jan2003"
assert r(N) == 1
scalar f31 = r(mean)
display "jan_2003 = " %20.6f f31
* f32 = jul_2003; expected 7335634.0
quietly summarize value if role == "jul2003"
assert r(N) == 1
scalar f32 = r(mean)
display "jul_2003 = " %20.6f f32
* f33 = ratio_2003; expected 1.6246618901651855
scalar f33 = f31/f32
display "ratio_2003 = " %20.6f f33
* f34 = jan_2004; expected 12871299.0
quietly summarize value if role == "jan2004"
assert r(N) == 1
scalar f34 = r(mean)
display "jan_2004 = " %20.6f f34
* f35 = jul_2004; expected 7713196.0
quietly summarize value if role == "jul2004"
assert r(N) == 1
scalar f35 = r(mean)
display "jul_2004 = " %20.6f f35
* f36 = ratio_2004; expected 1.6687374468378606
scalar f36 = f34/f35
display "ratio_2004 = " %20.6f f36
* f37 = jan_2005; expected 12736733.0
quietly summarize value if role == "jan2005"
assert r(N) == 1
scalar f37 = r(mean)
display "jan_2005 = " %20.6f f37
* f38 = jul_2005; expected 8119513.0
quietly summarize value if role == "jul2005"
assert r(N) == 1
scalar f38 = r(mean)
display "jul_2005 = " %20.6f f38
* f39 = ratio_2005; expected 1.5686572581385114
scalar f39 = f37/f38
display "ratio_2005 = " %20.6f f39
* f40 = jan_2006; expected 13524386.0
quietly summarize value if role == "jan2006"
assert r(N) == 1
scalar f40 = r(mean)
display "jan_2006 = " %20.6f f40
* f41 = jul_2006; expected 7554671.0
quietly summarize value if role == "jul2006"
assert r(N) == 1
scalar f41 = r(mean)
display "jul_2006 = " %20.6f f41
* f42 = ratio_2006; expected 1.790201849954816
scalar f42 = f40/f41
display "ratio_2006 = " %20.6f f42
* f43 = jan_2007; expected 12913598.0
quietly summarize value if role == "jan2007"
assert r(N) == 1
scalar f43 = r(mean)
display "jan_2007 = " %20.6f f43
* f44 = jul_2007; expected 8419069.0
quietly summarize value if role == "jul2007"
assert r(N) == 1
scalar f44 = r(mean)
display "jul_2007 = " %20.6f f44
* f45 = ratio_2007; expected 1.533851070706274
scalar f45 = f43/f44
display "ratio_2007 = " %20.6f f45
* f46 = jan_2008; expected 13165556.0
quietly summarize value if role == "jan2008"
assert r(N) == 1
scalar f46 = r(mean)
display "jan_2008 = " %20.6f f46
* f47 = jul_2008; expected 8459037.0
quietly summarize value if role == "jul2008"
assert r(N) == 1
scalar f47 = r(mean)
display "jul_2008 = " %20.6f f47
* f48 = ratio_2008; expected 1.556389456624909
scalar f48 = f46/f47
display "ratio_2008 = " %20.6f f48
* f49 = jan_2009; expected 13518477.0
quietly summarize value if role == "jan2009"
assert r(N) == 1
scalar f49 = r(mean)
display "jan_2009 = " %20.6f f49
* f50 = jul_2009; expected 7521234.0
quietly summarize value if role == "jul2009"
assert r(N) == 1
scalar f50 = r(mean)
display "jul_2009 = " %20.6f f50
* f51 = ratio_2009; expected 1.7973748722616527
scalar f51 = f49/f50
display "ratio_2009 = " %20.6f f51
* f52 = jan_2010; expected 14978434.0
quietly summarize value if role == "jan2010"
assert r(N) == 1
scalar f52 = r(mean)
display "jan_2010 = " %20.6f f52
* f53 = jul_2010; expected 7939945.0
quietly summarize value if role == "jul2010"
assert r(N) == 1
scalar f53 = r(mean)
display "jul_2010 = " %20.6f f53
* f54 = ratio_2010; expected 1.8864657122939767
scalar f54 = f52/f53
display "ratio_2010 = " %20.6f f54
* f55 = jan_2011; expected 13600688.0
quietly summarize value if role == "jan2011"
assert r(N) == 1
scalar f55 = r(mean)
display "jan_2011 = " %20.6f f55
* f56 = jul_2011; expected 8179645.0
quietly summarize value if role == "jul2011"
assert r(N) == 1
scalar f56 = r(mean)
display "jul_2011 = " %20.6f f56
* f57 = ratio_2011; expected 1.662747955443054
scalar f57 = f55/f56
display "ratio_2011 = " %20.6f f57
* f58 = jan_2012; expected 13544198.0
quietly summarize value if role == "jan2012"
assert r(N) == 1
scalar f58 = r(mean)
display "jan_2012 = " %20.6f f58
* f59 = jul_2012; expected 8493461.0
quietly summarize value if role == "jul2012"
assert r(N) == 1
scalar f59 = r(mean)
display "jul_2012 = " %20.6f f59
* f60 = ratio_2012; expected 1.594661822783433
scalar f60 = f58/f59
display "ratio_2012 = " %20.6f f60
* f61 = jan_2013; expected 14366100.0
quietly summarize value if role == "jan2013"
assert r(N) == 1
scalar f61 = r(mean)
display "jan_2013 = " %20.6f f61
* f62 = jul_2013; expected 8145165.0
quietly summarize value if role == "jul2013"
assert r(N) == 1
scalar f62 = r(mean)
display "jul_2013 = " %20.6f f62
* f63 = ratio_2013; expected 1.7637580085854614
scalar f63 = f61/f62
display "ratio_2013 = " %20.6f f63
* f64 = jan_2014; expected 13953743.0
quietly summarize value if role == "jan2014"
assert r(N) == 1
scalar f64 = r(mean)
display "jan_2014 = " %20.6f f64
* f65 = jul_2014; expected 7848456.0
quietly summarize value if role == "jul2014"
assert r(N) == 1
scalar f65 = r(mean)
display "jul_2014 = " %20.6f f65
* f66 = ratio_2014; expected 1.77789656972021
scalar f66 = f64/f65
display "ratio_2014 = " %20.6f f66
* f67 = jan_2015; expected 13590860.0
quietly summarize value if role == "jan2015"
assert r(N) == 1
scalar f67 = r(mean)
display "jan_2015 = " %20.6f f67
* f68 = jul_2015; expected 9051738.0
quietly summarize value if role == "jul2015"
assert r(N) == 1
scalar f68 = r(mean)
display "jul_2015 = " %20.6f f68
* f69 = ratio_2015; expected 1.501464138710157
scalar f69 = f67/f68
display "ratio_2015 = " %20.6f f69
* f70 = jan_2016; expected 15079852.0
quietly summarize value if role == "jan2016"
assert r(N) == 1
scalar f70 = r(mean)
display "jan_2016 = " %20.6f f70
* f71 = jul_2016; expected 8512738.0
quietly summarize value if role == "jul2016"
assert r(N) == 1
scalar f71 = r(mean)
display "jul_2016 = " %20.6f f71
* f72 = ratio_2016; expected 1.7714455678067385
scalar f72 = f70/f71
display "ratio_2016 = " %20.6f f72
* f73 = jan_2017; expected 13902816.0
quietly summarize value if role == "jan2017"
assert r(N) == 1
scalar f73 = r(mean)
display "jan_2017 = " %20.6f f73
* f74 = jul_2017; expected 8619825.0
quietly summarize value if role == "jul2017"
assert r(N) == 1
scalar f74 = r(mean)
display "jul_2017 = " %20.6f f74
* f75 = ratio_2017; expected 1.6128884287093996
scalar f75 = f73/f74
display "ratio_2017 = " %20.6f f75
* f76 = jan_2018; expected 14523948.0
quietly summarize value if role == "jan2018"
assert r(N) == 1
scalar f76 = r(mean)
display "jan_2018 = " %20.6f f76
* f77 = jul_2018; expected 8389253.0
quietly summarize value if role == "jul2018"
assert r(N) == 1
scalar f77 = r(mean)
display "jul_2018 = " %20.6f f77
* f78 = ratio_2018; expected 1.731256406261678
scalar f78 = f76/f77
display "ratio_2018 = " %20.6f f78
* f79 = jan_2019; expected 14564611.0
quietly summarize value if role == "jan2019"
assert r(N) == 1
scalar f79 = r(mean)
display "jan_2019 = " %20.6f f79
* f80 = jul_2019; expected 8634674.0
quietly summarize value if role == "jul2019"
assert r(N) == 1
scalar f80 = r(mean)
display "jul_2019 = " %20.6f f80
* f81 = ratio_2019; expected 1.6867586431172734
scalar f81 = f79/f80
display "ratio_2019 = " %20.6f f81
* f82 = jan_2020; expected 13457277.0
quietly summarize value if role == "jan2020"
assert r(N) == 1
scalar f82 = r(mean)
display "jan_2020 = " %20.6f f82
* f83 = jul_2020; expected 9000051.0
quietly summarize value if role == "jul2020"
assert r(N) == 1
scalar f83 = r(mean)
display "jul_2020 = " %20.6f f83
* f84 = ratio_2020; expected 1.4952445269476806
scalar f84 = f82/f83
display "ratio_2020 = " %20.6f f84
* f85 = jan_2021; expected 15587894.0
quietly summarize value if role == "jan2021"
assert r(N) == 1
scalar f85 = r(mean)
display "jan_2021 = " %20.6f f85
* f86 = jul_2021; expected 8815496.0
quietly summarize value if role == "jul2021"
assert r(N) == 1
scalar f86 = r(mean)
display "jul_2021 = " %20.6f f86
* f87 = ratio_2021; expected 1.7682378847429572
scalar f87 = f85/f86
display "ratio_2021 = " %20.6f f87
* f88 = jan_2022; expected 13864041.0
quietly summarize value if role == "jan2022"
assert r(N) == 1
scalar f88 = r(mean)
display "jan_2022 = " %20.6f f88
* f89 = jul_2022; expected 9226118.0
quietly summarize value if role == "jul2022"
assert r(N) == 1
scalar f89 = r(mean)
display "jul_2022 = " %20.6f f89
* f90 = ratio_2022; expected 1.5026949579443922
scalar f90 = f88/f89
display "ratio_2022 = " %20.6f f90
* f91 = jan_2023; expected 13674918.0
quietly summarize value if role == "jan2023"
assert r(N) == 1
scalar f91 = r(mean)
display "jan_2023 = " %20.6f f91
* f92 = jul_2023; expected 8997694.0
quietly summarize value if role == "jul2023"
assert r(N) == 1
scalar f92 = r(mean)
display "jul_2023 = " %20.6f f92
* f93 = ratio_2023; expected 1.5198247462071948
scalar f93 = f91/f92
display "ratio_2023 = " %20.6f f93
* f94 = jan_2024; expected 15381917.0
quietly summarize value if role == "jan2024"
assert r(N) == 1
scalar f94 = r(mean)
display "jan_2024 = " %20.6f f94
* f95 = jul_2024; expected 9226514.0
quietly summarize value if role == "jul2024"
assert r(N) == 1
scalar f95 = r(mean)
display "jul_2024 = " %20.6f f95
* f96 = ratio_2024; expected 1.6671428667425205
scalar f96 = f94/f95
display "ratio_2024 = " %20.6f f96
* f97 = jan_2025; expected 14752994.0
quietly summarize value if role == "jan2025"
assert r(N) == 1
scalar f97 = r(mean)
display "jan_2025 = " %20.6f f97
* f98 = jul_2025; expected 9221771.0
quietly summarize value if role == "jul2025"
assert r(N) == 1
scalar f98 = r(mean)
display "jul_2025 = " %20.6f f98
* f99 = ratio_2025; expected 1.599800515540887
scalar f99 = f97/f98
display "ratio_2025 = " %20.6f f99
* f100 = jan_2026; expected 16182984.0
quietly summarize value if role == "jan2026"
assert r(N) == 1
scalar f100 = r(mean)
display "jan_2026 = " %20.6f f100
* f101 = jul_2026; expected 9469289.0
quietly summarize value if role == "jul2026"
assert r(N) == 1
scalar f101 = r(mean)
display "jul_2026 = " %20.6f f101
* f102 = ratio_2026; expected 1.7089967367138124
scalar f102 = f100/f101
display "ratio_2026 = " %20.6f f102
* f103 = max_month_mwh; expected 16182984.0
quietly summarize value if role == "all"
scalar f103 = r(max)
display "max_month_mwh = " %20.6f f103
* f104 = max_month; expected 2026-01
quietly summarize value if role == "all"
levelsof label if role == "all" & value == r(max), local(f104) clean
display "max_month = `f104'"
