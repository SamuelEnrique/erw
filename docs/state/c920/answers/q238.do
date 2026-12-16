* Reprint the figures of question q238 of chain 920 from q238.csv (Stata; not run here).
* How many tons of CO2 did the country's power plants put out for each American in 2026?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q238.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = co2_1990; expected 1953699000.0
quietly summarize value if role == "co21990"
assert r(N) == 1
scalar f1 = r(mean)
display "co2_1990 = " %20.6f f1
* f2 = pop_1990; expected 249623000.0
quietly summarize value if role == "pop1990"
assert r(N) == 1
scalar f2 = r(mean)
display "pop_1990 = " %20.6f f2
* f3 = t_pp_1990; expected 7.826598510553915
scalar f3 = f1/f2
display "t_pp_1990 = " %20.6f f3
* f4 = co2_1991; expected 1950466000.0
quietly summarize value if role == "co21991"
assert r(N) == 1
scalar f4 = r(mean)
display "co2_1991 = " %20.6f f4
* f5 = pop_1991; expected 252981000.0
quietly summarize value if role == "pop1991"
assert r(N) == 1
scalar f5 = r(mean)
display "pop_1991 = " %20.6f f5
* f6 = t_pp_1991; expected 7.709930785315893
scalar f6 = f4/f5
display "t_pp_1991 = " %20.6f f6
* f7 = co2_1992; expected 1972275000.0
quietly summarize value if role == "co21992"
assert r(N) == 1
scalar f7 = r(mean)
display "co2_1992 = " %20.6f f7
* f8 = pop_1992; expected 256514000.0
quietly summarize value if role == "pop1992"
assert r(N) == 1
scalar f8 = r(mean)
display "pop_1992 = " %20.6f f8
* f9 = t_pp_1992; expected 7.6887616270456975
scalar f9 = f7/f8
display "t_pp_1992 = " %20.6f f9
* f10 = co2_1993; expected 2057053000.0
quietly summarize value if role == "co21993"
assert r(N) == 1
scalar f10 = r(mean)
display "co2_1993 = " %20.6f f10
* f11 = pop_1993; expected 259919000.0
quietly summarize value if role == "pop1993"
assert r(N) == 1
scalar f11 = r(mean)
display "pop_1993 = " %20.6f f11
* f12 = t_pp_1993; expected 7.9142078878419815
scalar f12 = f10/f11
display "t_pp_1993 = " %20.6f f12
* f13 = co2_1994; expected 2088138000.0
quietly summarize value if role == "co21994"
assert r(N) == 1
scalar f13 = r(mean)
display "co2_1994 = " %20.6f f13
* f14 = pop_1994; expected 263126000.0
quietly summarize value if role == "pop1994"
assert r(N) == 1
scalar f14 = r(mean)
display "pop_1994 = " %20.6f f14
* f15 = t_pp_1994; expected 7.935886229411005
scalar f15 = f13/f14
display "t_pp_1994 = " %20.6f f15
* f16 = co2_1995; expected 2108006000.0
quietly summarize value if role == "co21995"
assert r(N) == 1
scalar f16 = r(mean)
display "co2_1995 = " %20.6f f16
* f17 = pop_1995; expected 266278000.0
quietly summarize value if role == "pop1995"
assert r(N) == 1
scalar f17 = r(mean)
display "pop_1995 = " %20.6f f17
* f18 = t_pp_1995; expected 7.916560887493522
scalar f18 = f16/f17
display "t_pp_1995 = " %20.6f f18
* f19 = co2_1996; expected 2186980000.0
quietly summarize value if role == "co21996"
assert r(N) == 1
scalar f19 = r(mean)
display "co2_1996 = " %20.6f f19
* f20 = pop_1996; expected 269394000.0
quietly summarize value if role == "pop1996"
assert r(N) == 1
scalar f20 = r(mean)
display "pop_1996 = " %20.6f f20
* f21 = t_pp_1996; expected 8.118146655085116
scalar f21 = f19/f20
display "t_pp_1996 = " %20.6f f21
* f22 = co2_1997; expected 2259322000.0
quietly summarize value if role == "co21997"
assert r(N) == 1
scalar f22 = r(mean)
display "co2_1997 = " %20.6f f22
* f23 = pop_1997; expected 272647000.0
quietly summarize value if role == "pop1997"
assert r(N) == 1
scalar f23 = r(mean)
display "pop_1997 = " %20.6f f23
* f24 = t_pp_1997; expected 8.28661969506358
scalar f24 = f22/f23
display "t_pp_1997 = " %20.6f f24
* f25 = co2_1998; expected 2351600000.0
quietly summarize value if role == "co21998"
assert r(N) == 1
scalar f25 = r(mean)
display "co2_1998 = " %20.6f f25
* f26 = pop_1998; expected 275854000.0
quietly summarize value if role == "pop1998"
assert r(N) == 1
scalar f26 = r(mean)
display "pop_1998 = " %20.6f f26
* f27 = t_pp_1998; expected 8.524799350380999
scalar f27 = f25/f26
display "t_pp_1998 = " %20.6f f27
* f28 = co2_1999; expected 2366302000.0
quietly summarize value if role == "co21999"
assert r(N) == 1
scalar f28 = r(mean)
display "co2_1999 = " %20.6f f28
* f29 = pop_1999; expected 279040000.0
quietly summarize value if role == "pop1999"
assert r(N) == 1
scalar f29 = r(mean)
display "pop_1999 = " %20.6f f29
* f30 = t_pp_1999; expected 8.480153383027522
scalar f30 = f28/f29
display "t_pp_1999 = " %20.6f f30
* f31 = co2_2000; expected 2470834000.0
quietly summarize value if role == "co22000"
assert r(N) == 1
scalar f31 = r(mean)
display "co2_2000 = " %20.6f f31
* f32 = pop_2000; expected 282162000.0
quietly summarize value if role == "pop2000"
assert r(N) == 1
scalar f32 = r(mean)
display "pop_2000 = " %20.6f f32
* f33 = t_pp_2000; expected 8.756792197390151
scalar f33 = f31/f32
display "t_pp_2000 = " %20.6f f33
* f34 = co2_2001; expected 2418607000.0
quietly summarize value if role == "co22001"
assert r(N) == 1
scalar f34 = r(mean)
display "co2_2001 = " %20.6f f34
* f35 = pop_2001; expected 284969000.0
quietly summarize value if role == "pop2001"
assert r(N) == 1
scalar f35 = r(mean)
display "pop_2001 = " %20.6f f35
* f36 = t_pp_2001; expected 8.487263526909945
scalar f36 = f34/f35
display "t_pp_2001 = " %20.6f f36
* f37 = co2_2002; expected 2423963000.0
quietly summarize value if role == "co22002"
assert r(N) == 1
scalar f37 = r(mean)
display "co2_2002 = " %20.6f f37
* f38 = pop_2002; expected 287625000.0
quietly summarize value if role == "pop2002"
assert r(N) == 1
scalar f38 = r(mean)
display "pop_2002 = " %20.6f f38
* f39 = t_pp_2002; expected 8.427511516731856
scalar f39 = f37/f38
display "t_pp_2002 = " %20.6f f39
* f40 = co2_2003; expected 2445094000.0
quietly summarize value if role == "co22003"
assert r(N) == 1
scalar f40 = r(mean)
display "co2_2003 = " %20.6f f40
* f41 = pop_2003; expected 290108000.0
quietly summarize value if role == "pop2003"
assert r(N) == 1
scalar f41 = r(mean)
display "pop_2003 = " %20.6f f41
* f42 = t_pp_2003; expected 8.428219835371655
scalar f42 = f40/f41
display "t_pp_2003 = " %20.6f f42
* f43 = co2_2004; expected 2486982000.0
quietly summarize value if role == "co22004"
assert r(N) == 1
scalar f43 = r(mean)
display "co2_2004 = " %20.6f f43
* f44 = pop_2004; expected 292805000.0
quietly summarize value if role == "pop2004"
assert r(N) == 1
scalar f44 = r(mean)
display "pop_2004 = " %20.6f f44
* f45 = t_pp_2004; expected 8.493645941838425
scalar f45 = f43/f44
display "t_pp_2004 = " %20.6f f45
* f46 = co2_2005; expected 2543838000.0
quietly summarize value if role == "co22005"
assert r(N) == 1
scalar f46 = r(mean)
display "co2_2005 = " %20.6f f46
* f47 = pop_2005; expected 295517000.0
quietly summarize value if role == "pop2005"
assert r(N) == 1
scalar f47 = r(mean)
display "pop_2005 = " %20.6f f47
* f48 = t_pp_2005; expected 8.60809361221182
scalar f48 = f46/f47
display "t_pp_2005 = " %20.6f f48
* f49 = co2_2006; expected 2488918000.0
quietly summarize value if role == "co22006"
assert r(N) == 1
scalar f49 = r(mean)
display "co2_2006 = " %20.6f f49
* f50 = pop_2006; expected 298380000.0
quietly summarize value if role == "pop2006"
assert r(N) == 1
scalar f50 = r(mean)
display "pop_2006 = " %20.6f f50
* f51 = t_pp_2006; expected 8.341437093638984
scalar f51 = f49/f50
display "t_pp_2006 = " %20.6f f51
* f52 = co2_2007; expected 2547032000.0
quietly summarize value if role == "co22007"
assert r(N) == 1
scalar f52 = r(mean)
display "co2_2007 = " %20.6f f52
* f53 = pop_2007; expected 301231000.0
quietly summarize value if role == "pop2007"
assert r(N) == 1
scalar f53 = r(mean)
display "pop_2007 = " %20.6f f53
* f54 = t_pp_2007; expected 8.455411295650181
scalar f54 = f52/f53
display "t_pp_2007 = " %20.6f f54
* f55 = co2_2008; expected 2484012000.0
quietly summarize value if role == "co22008"
assert r(N) == 1
scalar f55 = r(mean)
display "co2_2008 = " %20.6f f55
* f56 = pop_2008; expected 304094000.0
quietly summarize value if role == "pop2008"
assert r(N) == 1
scalar f56 = r(mean)
display "pop_2008 = " %20.6f f56
* f57 = t_pp_2008; expected 8.168566298578728
scalar f57 = f55/f56
display "t_pp_2008 = " %20.6f f57
* f58 = co2_2009; expected 2269508000.0
quietly summarize value if role == "co22009"
assert r(N) == 1
scalar f58 = r(mean)
display "co2_2009 = " %20.6f f58
* f59 = pop_2009; expected 306772000.0
quietly summarize value if role == "pop2009"
assert r(N) == 1
scalar f59 = r(mean)
display "pop_2009 = " %20.6f f59
* f60 = t_pp_2009; expected 7.39802850325323
scalar f60 = f58/f59
display "t_pp_2009 = " %20.6f f60
* f61 = co2_2010; expected 2388596000.0
quietly summarize value if role == "co22010"
assert r(N) == 1
scalar f61 = r(mean)
display "co2_2010 = " %20.6f f61
* f62 = pop_2010; expected 309327000.0
quietly summarize value if role == "pop2010"
assert r(N) == 1
scalar f62 = r(mean)
display "pop_2010 = " %20.6f f62
* f63 = t_pp_2010; expected 7.721912409844598
scalar f63 = f61/f62
display "t_pp_2010 = " %20.6f f63
* f64 = co2_2011; expected 2287071000.0
quietly summarize value if role == "co22011"
assert r(N) == 1
scalar f64 = r(mean)
display "co2_2011 = " %20.6f f64
* f65 = pop_2011; expected 311583000.0
quietly summarize value if role == "pop2011"
assert r(N) == 1
scalar f65 = r(mean)
display "pop_2011 = " %20.6f f65
* f66 = t_pp_2011; expected 7.3401661836493
scalar f66 = f64/f65
display "t_pp_2011 = " %20.6f f66
* f67 = co2_2012; expected 2156875000.0
quietly summarize value if role == "co22012"
assert r(N) == 1
scalar f67 = r(mean)
display "co2_2012 = " %20.6f f67
* f68 = pop_2012; expected 313878000.0
quietly summarize value if role == "pop2012"
assert r(N) == 1
scalar f68 = r(mean)
display "pop_2012 = " %20.6f f68
* f69 = t_pp_2012; expected 6.8716985580384735
scalar f69 = f67/f68
display "t_pp_2012 = " %20.6f f69
* f70 = co2_2013; expected 2173806000.0
quietly summarize value if role == "co22013"
assert r(N) == 1
scalar f70 = r(mean)
display "co2_2013 = " %20.6f f70
* f71 = pop_2013; expected 316060000.0
quietly summarize value if role == "pop2013"
assert r(N) == 1
scalar f71 = r(mean)
display "pop_2013 = " %20.6f f71
* f72 = t_pp_2013; expected 6.877826994874391
scalar f72 = f70/f71
display "t_pp_2013 = " %20.6f f72
* f73 = co2_2014; expected 2168284000.0
quietly summarize value if role == "co22014"
assert r(N) == 1
scalar f73 = r(mean)
display "co2_2014 = " %20.6f f73
* f74 = pop_2014; expected 318386000.0
quietly summarize value if role == "pop2014"
assert r(N) == 1
scalar f74 = r(mean)
display "pop_2014 = " %20.6f f74
* f75 = t_pp_2014; expected 6.810236631007645
scalar f75 = f73/f74
display "t_pp_2014 = " %20.6f f75
* f76 = co2_2015; expected 2031452000.0
quietly summarize value if role == "co22015"
assert r(N) == 1
scalar f76 = r(mean)
display "co2_2015 = " %20.6f f76
* f77 = pop_2015; expected 320739000.0
quietly summarize value if role == "pop2015"
assert r(N) == 1
scalar f77 = r(mean)
display "pop_2015 = " %20.6f f77
* f78 = t_pp_2015; expected 6.33366070231559
scalar f78 = f76/f77
display "t_pp_2015 = " %20.6f f78
* f79 = co2_2016; expected 1928401000.0
quietly summarize value if role == "co22016"
assert r(N) == 1
scalar f79 = r(mean)
display "co2_2016 = " %20.6f f79
* f80 = pop_2016; expected 323072000.0
quietly summarize value if role == "pop2016"
assert r(N) == 1
scalar f80 = r(mean)
display "pop_2016 = " %20.6f f80
* f81 = t_pp_2016; expected 5.968951193541997
scalar f81 = f79/f80
display "t_pp_2016 = " %20.6f f81
* f82 = co2_2017; expected 1849750000.0
quietly summarize value if role == "co22017"
assert r(N) == 1
scalar f82 = r(mean)
display "co2_2017 = " %20.6f f82
* f83 = pop_2017; expected 325122000.0
quietly summarize value if role == "pop2017"
assert r(N) == 1
scalar f83 = r(mean)
display "pop_2017 = " %20.6f f83
* f84 = t_pp_2017; expected 5.689402747276407
scalar f84 = f82/f83
display "t_pp_2017 = " %20.6f f84
* f85 = co2_2018; expected 1872330000.0
quietly summarize value if role == "co22018"
assert r(N) == 1
scalar f85 = r(mean)
display "co2_2018 = " %20.6f f85
* f86 = pop_2018; expected 326838000.0
quietly summarize value if role == "pop2018"
assert r(N) == 1
scalar f86 = r(mean)
display "pop_2018 = " %20.6f f86
* f87 = t_pp_2018; expected 5.728617847373928
scalar f87 = f85/f86
display "t_pp_2018 = " %20.6f f87
* f88 = co2_2019; expected 1724873000.0
quietly summarize value if role == "co22019"
assert r(N) == 1
scalar f88 = r(mean)
display "co2_2019 = " %20.6f f88
* f89 = pop_2019; expected 328330000.0
quietly summarize value if role == "pop2019"
assert r(N) == 1
scalar f89 = r(mean)
display "pop_2019 = " %20.6f f89
* f90 = t_pp_2019; expected 5.2534736393262875
scalar f90 = f88/f89
display "t_pp_2019 = " %20.6f f90
* f91 = co2_2020; expected 1553586000.0
quietly summarize value if role == "co22020"
assert r(N) == 1
scalar f91 = r(mean)
display "co2_2020 = " %20.6f f91
* f92 = pop_2020; expected 331578000.0
quietly summarize value if role == "pop2020"
assert r(N) == 1
scalar f92 = r(mean)
display "pop_2020 = " %20.6f f92
* f93 = t_pp_2020; expected 4.685431482185187
scalar f93 = f91/f92
display "t_pp_2020 = " %20.6f f93
* f94 = co2_2021; expected 1651911000.0
quietly summarize value if role == "co22021"
assert r(N) == 1
scalar f94 = r(mean)
display "co2_2021 = " %20.6f f94
* f95 = pop_2021; expected 332100000.0
quietly summarize value if role == "pop2021"
assert r(N) == 1
scalar f95 = r(mean)
display "pop_2021 = " %20.6f f95
* f96 = t_pp_2021; expected 4.974137308039747
scalar f96 = f94/f95
display "t_pp_2021 = " %20.6f f96
* f97 = co2_2022; expected 1650367000.0
quietly summarize value if role == "co22022"
assert r(N) == 1
scalar f97 = r(mean)
display "co2_2022 = " %20.6f f97
* f98 = pop_2022; expected 333996000.0
quietly summarize value if role == "pop2022"
assert r(N) == 1
scalar f98 = r(mean)
display "pop_2022 = " %20.6f f98
* f99 = t_pp_2022; expected 4.941277739853172
scalar f99 = f97/f98
display "t_pp_2022 = " %20.6f f99
* f100 = co2_2023; expected 1531554000.0
quietly summarize value if role == "co22023"
assert r(N) == 1
scalar f100 = r(mean)
display "co2_2023 = " %20.6f f100
* f101 = pop_2023; expected 336755000.0
quietly summarize value if role == "pop2023"
assert r(N) == 1
scalar f101 = r(mean)
display "pop_2023 = " %20.6f f101
* f102 = t_pp_2023; expected 4.547977015931464
scalar f102 = f100/f101
display "t_pp_2023 = " %20.6f f102
* f103 = co2_2024; expected 1537073000.0
quietly summarize value if role == "co22024"
assert r(N) == 1
scalar f103 = r(mean)
display "co2_2024 = " %20.6f f103
* f104 = pop_2024; expected 340004000.0
quietly summarize value if role == "pop2024"
assert r(N) == 1
scalar f104 = r(mean)
display "pop_2024 = " %20.6f f104
* f105 = t_pp_2024; expected 4.520749755885225
scalar f105 = f103/f104
display "t_pp_2024 = " %20.6f f105
* f106 = t_pp_pct_first; expected -42.23863981537905
scalar f106 = (f105/f3-1)*100
display "t_pp_pct_first = " %20.6f f106
* f107 = co2_pct_first; expected -21.324984043089547
scalar f107 = (f103/f1-1)*100
display "co2_pct_first = " %20.6f f107
