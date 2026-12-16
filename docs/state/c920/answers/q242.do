* Reprint the figures of question q242 of chain 920 from q242.csv (Stata; not run here).
* How much more natural gas does a home burn in January than in July?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q242.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = jan_2001; expected 976677.0
quietly summarize value if role == "jan2001"
assert r(N) == 1
scalar f1 = r(mean)
display "jan_2001 = " %20.6f f1
* f2 = jul_2001; expected 123777.0
quietly summarize value if role == "jul2001"
assert r(N) == 1
scalar f2 = r(mean)
display "jul_2001 = " %20.6f f2
* f3 = jan_over_jul_2001; expected 7.8906178046002085
scalar f3 = f1/f2
display "jan_over_jul_2001 = " %20.6f f3
* f4 = jan_2002; expected 815227.0
quietly summarize value if role == "jan2002"
assert r(N) == 1
scalar f4 = r(mean)
display "jan_2002 = " %20.6f f4
* f5 = jul_2002; expected 125065.0
quietly summarize value if role == "jul2002"
assert r(N) == 1
scalar f5 = r(mean)
display "jul_2002 = " %20.6f f5
* f6 = jan_over_jul_2002; expected 6.518426418262504
scalar f6 = f4/f5
display "jan_over_jul_2002 = " %20.6f f6
* f7 = jan_2003; expected 945975.0
quietly summarize value if role == "jan2003"
assert r(N) == 1
scalar f7 = r(mean)
display "jan_2003 = " %20.6f f7
* f8 = jul_2003; expected 126624.0
quietly summarize value if role == "jul2003"
assert r(N) == 1
scalar f8 = r(mean)
display "jul_2003 = " %20.6f f8
* f9 = jan_over_jul_2003; expected 7.470740144048522
scalar f9 = f7/f8
display "jan_over_jul_2003 = " %20.6f f9
* f10 = jan_2004; expected 962910.0
quietly summarize value if role == "jan2004"
assert r(N) == 1
scalar f10 = r(mean)
display "jan_2004 = " %20.6f f10
* f11 = jul_2004; expected 124882.0
quietly summarize value if role == "jul2004"
assert r(N) == 1
scalar f11 = r(mean)
display "jul_2004 = " %20.6f f11
* f12 = jan_over_jul_2004; expected 7.710558767476498
scalar f12 = f10/f11
display "jan_over_jul_2004 = " %20.6f f12
* f13 = jan_2005; expected 892345.0
quietly summarize value if role == "jan2005"
assert r(N) == 1
scalar f13 = r(mean)
display "jan_2005 = " %20.6f f13
* f14 = jul_2005; expected 122282.0
quietly summarize value if role == "jul2005"
assert r(N) == 1
scalar f14 = r(mean)
display "jul_2005 = " %20.6f f14
* f15 = jan_over_jul_2005; expected 7.29743543612306
scalar f15 = f13/f14
display "jan_over_jul_2005 = " %20.6f f15
* f16 = jan_2006; expected 713698.0
quietly summarize value if role == "jan2006"
assert r(N) == 1
scalar f16 = r(mean)
display "jan_2006 = " %20.6f f16
* f17 = jul_2006; expected 115586.0
quietly summarize value if role == "jul2006"
assert r(N) == 1
scalar f17 = r(mean)
display "jul_2006 = " %20.6f f17
* f18 = jan_over_jul_2006; expected 6.174605921132317
scalar f18 = f16/f17
display "jan_over_jul_2006 = " %20.6f f18
* f19 = jan_2007; expected 803075.0
quietly summarize value if role == "jan2007"
assert r(N) == 1
scalar f19 = r(mean)
display "jan_2007 = " %20.6f f19
* f20 = jul_2007; expected 117616.0
quietly summarize value if role == "jul2007"
assert r(N) == 1
scalar f20 = r(mean)
display "jul_2007 = " %20.6f f20
* f21 = jan_over_jul_2007; expected 6.827940076180112
scalar f21 = f19/f20
display "jan_over_jul_2007 = " %20.6f f21
* f22 = jan_2008; expected 883643.0
quietly summarize value if role == "jan2008"
assert r(N) == 1
scalar f22 = r(mean)
display "jan_2008 = " %20.6f f22
* f23 = jul_2008; expected 118416.0
quietly summarize value if role == "jul2008"
assert r(N) == 1
scalar f23 = r(mean)
display "jul_2008 = " %20.6f f23
* f24 = jan_over_jul_2008; expected 7.462192609106878
scalar f24 = f22/f23
display "jan_over_jul_2008 = " %20.6f f24
* f25 = jan_2009; expected 947740.0
quietly summarize value if role == "jan2009"
assert r(N) == 1
scalar f25 = r(mean)
display "jan_2009 = " %20.6f f25
* f26 = jul_2009; expected 118624.0
quietly summarize value if role == "jul2009"
assert r(N) == 1
scalar f26 = r(mean)
display "jul_2009 = " %20.6f f26
* f27 = jan_over_jul_2009; expected 7.989445643377394
scalar f27 = f25/f26
display "jan_over_jul_2009 = " %20.6f f27
* f28 = jan_2010; expected 932605.0
quietly summarize value if role == "jan2010"
assert r(N) == 1
scalar f28 = r(mean)
display "jan_2010 = " %20.6f f28
* f29 = jul_2010; expected 111307.0
quietly summarize value if role == "jul2010"
assert r(N) == 1
scalar f29 = r(mean)
display "jul_2010 = " %20.6f f29
* f30 = jan_over_jul_2010; expected 8.37867339879792
scalar f30 = f28/f29
display "jan_over_jul_2010 = " %20.6f f30
* f31 = jan_2011; expected 969775.0
quietly summarize value if role == "jan2011"
assert r(N) == 1
scalar f31 = r(mean)
display "jan_2011 = " %20.6f f31
* f32 = jul_2011; expected 114187.0
quietly summarize value if role == "jul2011"
assert r(N) == 1
scalar f32 = r(mean)
display "jul_2011 = " %20.6f f32
* f33 = jan_over_jul_2011; expected 8.492866963840017
scalar f33 = f31/f32
display "jan_over_jul_2011 = " %20.6f f33
* f34 = jan_2012; expected 794368.0
quietly summarize value if role == "jan2012"
assert r(N) == 1
scalar f34 = r(mean)
display "jan_2012 = " %20.6f f34
* f35 = jul_2012; expected 107517.0
quietly summarize value if role == "jul2012"
assert r(N) == 1
scalar f35 = r(mean)
display "jul_2012 = " %20.6f f35
* f36 = jan_over_jul_2012; expected 7.388301384897272
scalar f36 = f34/f35
display "jan_over_jul_2012 = " %20.6f f36
* f37 = jan_2013; expected 872291.0
quietly summarize value if role == "jan2013"
assert r(N) == 1
scalar f37 = r(mean)
display "jan_2013 = " %20.6f f37
* f38 = jul_2013; expected 111509.0
quietly summarize value if role == "jul2013"
assert r(N) == 1
scalar f38 = r(mean)
display "jul_2013 = " %20.6f f38
* f39 = jan_over_jul_2013; expected 7.822606247029388
scalar f39 = f37/f38
display "jan_over_jul_2013 = " %20.6f f39
* f40 = jan_2014; expected 1037197.0
quietly summarize value if role == "jan2014"
assert r(N) == 1
scalar f40 = r(mean)
display "jan_2014 = " %20.6f f40
* f41 = jul_2014; expected 112785.0
quietly summarize value if role == "jul2014"
assert r(N) == 1
scalar f41 = r(mean)
display "jul_2014 = " %20.6f f41
* f42 = jan_over_jul_2014; expected 9.19623176840892
scalar f42 = f40/f41
display "jan_over_jul_2014 = " %20.6f f42
* f43 = jan_2015; expected 937954.0
quietly summarize value if role == "jan2015"
assert r(N) == 1
scalar f43 = r(mean)
display "jan_2015 = " %20.6f f43
* f44 = jul_2015; expected 108160.0
quietly summarize value if role == "jul2015"
assert r(N) == 1
scalar f44 = r(mean)
display "jul_2015 = " %20.6f f44
* f45 = jan_over_jul_2015; expected 8.67191198224852
scalar f45 = f43/f44
display "jan_over_jul_2015 = " %20.6f f45
* f46 = jan_2016; expected 878936.0
quietly summarize value if role == "jan2016"
assert r(N) == 1
scalar f46 = r(mean)
display "jan_2016 = " %20.6f f46
* f47 = jul_2016; expected 106420.0
quietly summarize value if role == "jul2016"
assert r(N) == 1
scalar f47 = r(mean)
display "jul_2016 = " %20.6f f47
* f48 = jan_over_jul_2016; expected 8.25912422476978
scalar f48 = f46/f47
display "jan_over_jul_2016 = " %20.6f f48
* f49 = jan_2017; expected 830917.0
quietly summarize value if role == "jan2017"
assert r(N) == 1
scalar f49 = r(mean)
display "jan_2017 = " %20.6f f49
* f50 = jul_2017; expected 107443.0
quietly summarize value if role == "jul2017"
assert r(N) == 1
scalar f50 = r(mean)
display "jul_2017 = " %20.6f f50
* f51 = jan_over_jul_2017; expected 7.733561050975866
scalar f51 = f49/f50
display "jan_over_jul_2017 = " %20.6f f51
* f52 = jan_2018; expected 981276.0
quietly summarize value if role == "jan2018"
assert r(N) == 1
scalar f52 = r(mean)
display "jan_2018 = " %20.6f f52
* f53 = jul_2018; expected 105918.0
quietly summarize value if role == "jul2018"
assert r(N) == 1
scalar f53 = r(mean)
display "jul_2018 = " %20.6f f53
* f54 = jan_over_jul_2018; expected 9.264487622500425
scalar f54 = f52/f53
display "jan_over_jul_2018 = " %20.6f f54
* f55 = jan_2019; expected 953787.0
quietly summarize value if role == "jan2019"
assert r(N) == 1
scalar f55 = r(mean)
display "jan_2019 = " %20.6f f55
* f56 = jul_2019; expected 111761.0
quietly summarize value if role == "jul2019"
assert r(N) == 1
scalar f56 = r(mean)
display "jul_2019 = " %20.6f f56
* f57 = jan_over_jul_2019; expected 8.534166659210278
scalar f57 = f55/f56
display "jan_over_jul_2019 = " %20.6f f57
* f58 = jan_2020; expected 824885.0
quietly summarize value if role == "jan2020"
assert r(N) == 1
scalar f58 = r(mean)
display "jan_2020 = " %20.6f f58
* f59 = jul_2020; expected 118141.0
quietly summarize value if role == "jul2020"
assert r(N) == 1
scalar f59 = r(mean)
display "jul_2020 = " %20.6f f59
* f60 = jan_over_jul_2020; expected 6.982207700967488
scalar f60 = f58/f59
display "jan_over_jul_2020 = " %20.6f f60
* f61 = jan_2021; expected 895265.0
quietly summarize value if role == "jan2021"
assert r(N) == 1
scalar f61 = r(mean)
display "jan_2021 = " %20.6f f61
* f62 = jul_2021; expected 112879.0
quietly summarize value if role == "jul2021"
assert r(N) == 1
scalar f62 = r(mean)
display "jul_2021 = " %20.6f f62
* f63 = jan_over_jul_2021; expected 7.931191807156336
scalar f63 = f61/f62
display "jan_over_jul_2021 = " %20.6f f63
* f64 = jan_2022; expected 957545.0
quietly summarize value if role == "jan2022"
assert r(N) == 1
scalar f64 = r(mean)
display "jan_2022 = " %20.6f f64
* f65 = jul_2022; expected 110237.0
quietly summarize value if role == "jul2022"
assert r(N) == 1
scalar f65 = r(mean)
display "jul_2022 = " %20.6f f65
* f66 = jan_over_jul_2022; expected 8.686239647305351
scalar f66 = f64/f65
display "jan_over_jul_2022 = " %20.6f f66
* f67 = jan_2023; expected 807778.0
quietly summarize value if role == "jan2023"
assert r(N) == 1
scalar f67 = r(mean)
display "jan_2023 = " %20.6f f67
* f68 = jul_2023; expected 112572.0
quietly summarize value if role == "jul2023"
assert r(N) == 1
scalar f68 = r(mean)
display "jul_2023 = " %20.6f f68
* f69 = jan_over_jul_2023; expected 7.1756564687488895
scalar f69 = f67/f68
display "jan_over_jul_2023 = " %20.6f f69
* f70 = jan_2024; expected 933667.0
quietly summarize value if role == "jan2024"
assert r(N) == 1
scalar f70 = r(mean)
display "jan_2024 = " %20.6f f70
* f71 = jul_2024; expected 107427.0
quietly summarize value if role == "jul2024"
assert r(N) == 1
scalar f71 = r(mean)
display "jul_2024 = " %20.6f f71
* f72 = jan_over_jul_2024; expected 8.69117633369637
scalar f72 = f70/f71
display "jan_over_jul_2024 = " %20.6f f72
* f73 = jan_2025; expected 1036216.0
quietly summarize value if role == "jan2025"
assert r(N) == 1
scalar f73 = r(mean)
display "jan_2025 = " %20.6f f73
* f74 = jul_2025; expected 110844.0
quietly summarize value if role == "jul2025"
assert r(N) == 1
scalar f74 = r(mean)
display "jul_2025 = " %20.6f f74
* f75 = jan_over_jul_2025; expected 9.348417595900544
scalar f75 = f73/f74
display "jan_over_jul_2025 = " %20.6f f75
* f76 = jan_2026; expected 974032.0
quietly summarize value if role == "jan2026"
assert r(N) == 1
scalar f76 = r(mean)
display "jan_2026 = " %20.6f f76
* f77 = jul_2026; expected 110798.0
quietly summarize value if role == "jul2026"
assert r(N) == 1
scalar f77 = r(mean)
display "jul_2026 = " %20.6f f77
* f78 = jan_over_jul_2026; expected 8.791061210491165
scalar f78 = f76/f77
display "jan_over_jul_2026 = " %20.6f f78
* f79 = year_2025; expected 4842571.0
quietly summarize value if role == "y2025"
scalar f79 = r(sum)
display "year_2025 = " %20.6f f79
* f80 = jan25_share_of_year; expected 21.398054876221742
scalar f80 = f73/f79*100
display "jan25_share_of_year = " %20.6f f80
* f81 = jul25_share_of_year; expected 2.2889494031166504
scalar f81 = f74/f79*100
display "jul25_share_of_year = " %20.6f f81
* f82 = consumers; expected 73719064.0
quietly summarize value if role == "cons"
assert r(N) == 1
scalar f82 = r(mean)
display "consumers = " %20.6f f82
* f83 = jan26_mcf; expected 974032000.0
scalar f83 = f76*1000
display "jan26_mcf = " %20.6f f83
* f84 = jan26_mcf_home; expected 13.212755929728027
scalar f84 = f83/f82
display "jan26_mcf_home = " %20.6f f84
* f85 = jul26_mcf; expected 110798000.0
scalar f85 = f77*1000
display "jul26_mcf = " %20.6f f85
* f86 = jul26_mcf_home; expected 1.5029762179291912
scalar f86 = f85/f82
display "jul26_mcf_home = " %20.6f f86
