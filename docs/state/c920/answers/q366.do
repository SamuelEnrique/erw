* Reprint the figures of question q366 of chain 920 from q366.csv (Stata; not run here).
* How many Atlantic hurricanes were there in 2025, and how many reached the US?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q366.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = named_2000; expected 15.0
quietly summarize value if role == "named2000"
scalar f1 = r(N)
display "named_2000 = " %20.6f f1
* f2 = hu_2000; expected 8.0
quietly summarize value if role == "hu2000"
scalar f2 = r(N)
display "hu_2000 = " %20.6f f2
* f3 = major_2000; expected 3.0
quietly summarize value if role == "major2000"
scalar f3 = r(N)
display "major_2000 = " %20.6f f3
* f4 = lf_2000; expected 2.0
quietly summarize value if role == "lf2000"
scalar f4 = r(N)
display "lf_2000 = " %20.6f f4
* f5 = named_2001; expected 15.0
quietly summarize value if role == "named2001"
scalar f5 = r(N)
display "named_2001 = " %20.6f f5
* f6 = hu_2001; expected 9.0
quietly summarize value if role == "hu2001"
scalar f6 = r(N)
display "hu_2001 = " %20.6f f6
* f7 = major_2001; expected 4.0
quietly summarize value if role == "major2001"
scalar f7 = r(N)
display "major_2001 = " %20.6f f7
* f8 = lf_2001; expected 2.0
quietly summarize value if role == "lf2001"
scalar f8 = r(N)
display "lf_2001 = " %20.6f f8
* f9 = named_2002; expected 12.0
quietly summarize value if role == "named2002"
scalar f9 = r(N)
display "named_2002 = " %20.6f f9
* f10 = hu_2002; expected 4.0
quietly summarize value if role == "hu2002"
scalar f10 = r(N)
display "hu_2002 = " %20.6f f10
* f11 = major_2002; expected 2.0
quietly summarize value if role == "major2002"
scalar f11 = r(N)
display "major_2002 = " %20.6f f11
* f12 = lf_2002; expected 3.0
quietly summarize value if role == "lf2002"
scalar f12 = r(N)
display "lf_2002 = " %20.6f f12
* f13 = named_2003; expected 16.0
quietly summarize value if role == "named2003"
scalar f13 = r(N)
display "named_2003 = " %20.6f f13
* f14 = hu_2003; expected 7.0
quietly summarize value if role == "hu2003"
scalar f14 = r(N)
display "hu_2003 = " %20.6f f14
* f15 = major_2003; expected 3.0
quietly summarize value if role == "major2003"
scalar f15 = r(N)
display "major_2003 = " %20.6f f15
* f16 = lf_2003; expected 4.0
quietly summarize value if role == "lf2003"
scalar f16 = r(N)
display "lf_2003 = " %20.6f f16
* f17 = named_2004; expected 15.0
quietly summarize value if role == "named2004"
scalar f17 = r(N)
display "named_2004 = " %20.6f f17
* f18 = hu_2004; expected 9.0
quietly summarize value if role == "hu2004"
scalar f18 = r(N)
display "hu_2004 = " %20.6f f18
* f19 = major_2004; expected 6.0
quietly summarize value if role == "major2004"
scalar f19 = r(N)
display "major_2004 = " %20.6f f19
* f20 = lf_2004; expected 5.0
quietly summarize value if role == "lf2004"
scalar f20 = r(N)
display "lf_2004 = " %20.6f f20
* f21 = named_2005; expected 28.0
quietly summarize value if role == "named2005"
scalar f21 = r(N)
display "named_2005 = " %20.6f f21
* f22 = hu_2005; expected 15.0
quietly summarize value if role == "hu2005"
scalar f22 = r(N)
display "hu_2005 = " %20.6f f22
* f23 = major_2005; expected 7.0
quietly summarize value if role == "major2005"
scalar f23 = r(N)
display "major_2005 = " %20.6f f23
* f24 = lf_2005; expected 8.0
quietly summarize value if role == "lf2005"
scalar f24 = r(N)
display "lf_2005 = " %20.6f f24
* f25 = named_2006; expected 10.0
quietly summarize value if role == "named2006"
scalar f25 = r(N)
display "named_2006 = " %20.6f f25
* f26 = hu_2006; expected 5.0
quietly summarize value if role == "hu2006"
scalar f26 = r(N)
display "hu_2006 = " %20.6f f26
* f27 = major_2006; expected 2.0
quietly summarize value if role == "major2006"
scalar f27 = r(N)
display "major_2006 = " %20.6f f27
* f28 = named_2007; expected 15.0
quietly summarize value if role == "named2007"
scalar f28 = r(N)
display "named_2007 = " %20.6f f28
* f29 = hu_2007; expected 6.0
quietly summarize value if role == "hu2007"
scalar f29 = r(N)
display "hu_2007 = " %20.6f f29
* f30 = major_2007; expected 2.0
quietly summarize value if role == "major2007"
scalar f30 = r(N)
display "major_2007 = " %20.6f f30
* f31 = lf_2007; expected 4.0
quietly summarize value if role == "lf2007"
scalar f31 = r(N)
display "lf_2007 = " %20.6f f31
* f32 = named_2008; expected 16.0
quietly summarize value if role == "named2008"
scalar f32 = r(N)
display "named_2008 = " %20.6f f32
* f33 = hu_2008; expected 8.0
quietly summarize value if role == "hu2008"
scalar f33 = r(N)
display "hu_2008 = " %20.6f f33
* f34 = major_2008; expected 5.0
quietly summarize value if role == "major2008"
scalar f34 = r(N)
display "major_2008 = " %20.6f f34
* f35 = lf_2008; expected 6.0
quietly summarize value if role == "lf2008"
scalar f35 = r(N)
display "lf_2008 = " %20.6f f35
* f36 = named_2009; expected 9.0
quietly summarize value if role == "named2009"
scalar f36 = r(N)
display "named_2009 = " %20.6f f36
* f37 = hu_2009; expected 3.0
quietly summarize value if role == "hu2009"
scalar f37 = r(N)
display "hu_2009 = " %20.6f f37
* f38 = major_2009; expected 2.0
quietly summarize value if role == "major2009"
scalar f38 = r(N)
display "major_2009 = " %20.6f f38
* f39 = lf_2009; expected 1.0
quietly summarize value if role == "lf2009"
scalar f39 = r(N)
display "lf_2009 = " %20.6f f39
* f40 = named_2010; expected 19.0
quietly summarize value if role == "named2010"
scalar f40 = r(N)
display "named_2010 = " %20.6f f40
* f41 = hu_2010; expected 12.0
quietly summarize value if role == "hu2010"
scalar f41 = r(N)
display "hu_2010 = " %20.6f f41
* f42 = major_2010; expected 5.0
quietly summarize value if role == "major2010"
scalar f42 = r(N)
display "major_2010 = " %20.6f f42
* f43 = lf_2010; expected 6.0
quietly summarize value if role == "lf2010"
scalar f43 = r(N)
display "lf_2010 = " %20.6f f43
* f44 = named_2011; expected 19.0
quietly summarize value if role == "named2011"
scalar f44 = r(N)
display "named_2011 = " %20.6f f44
* f45 = hu_2011; expected 7.0
quietly summarize value if role == "hu2011"
scalar f45 = r(N)
display "hu_2011 = " %20.6f f45
* f46 = major_2011; expected 4.0
quietly summarize value if role == "major2011"
scalar f46 = r(N)
display "major_2011 = " %20.6f f46
* f47 = lf_2011; expected 1.0
quietly summarize value if role == "lf2011"
scalar f47 = r(N)
display "lf_2011 = " %20.6f f47
* f48 = named_2012; expected 19.0
quietly summarize value if role == "named2012"
scalar f48 = r(N)
display "named_2012 = " %20.6f f48
* f49 = hu_2012; expected 10.0
quietly summarize value if role == "hu2012"
scalar f49 = r(N)
display "hu_2012 = " %20.6f f49
* f50 = major_2012; expected 2.0
quietly summarize value if role == "major2012"
scalar f50 = r(N)
display "major_2012 = " %20.6f f50
* f51 = lf_2012; expected 4.0
quietly summarize value if role == "lf2012"
scalar f51 = r(N)
display "lf_2012 = " %20.6f f51
* f52 = named_2013; expected 14.0
quietly summarize value if role == "named2013"
scalar f52 = r(N)
display "named_2013 = " %20.6f f52
* f53 = hu_2013; expected 2.0
quietly summarize value if role == "hu2013"
scalar f53 = r(N)
display "hu_2013 = " %20.6f f53
* f54 = named_2014; expected 8.0
quietly summarize value if role == "named2014"
scalar f54 = r(N)
display "named_2014 = " %20.6f f54
* f55 = hu_2014; expected 6.0
quietly summarize value if role == "hu2014"
scalar f55 = r(N)
display "hu_2014 = " %20.6f f55
* f56 = major_2014; expected 2.0
quietly summarize value if role == "major2014"
scalar f56 = r(N)
display "major_2014 = " %20.6f f56
* f57 = lf_2014; expected 3.0
quietly summarize value if role == "lf2014"
scalar f57 = r(N)
display "lf_2014 = " %20.6f f57
* f58 = named_2015; expected 11.0
quietly summarize value if role == "named2015"
scalar f58 = r(N)
display "named_2015 = " %20.6f f58
* f59 = hu_2015; expected 4.0
quietly summarize value if role == "hu2015"
scalar f59 = r(N)
display "hu_2015 = " %20.6f f59
* f60 = major_2015; expected 2.0
quietly summarize value if role == "major2015"
scalar f60 = r(N)
display "major_2015 = " %20.6f f60
* f61 = lf_2015; expected 1.0
quietly summarize value if role == "lf2015"
scalar f61 = r(N)
display "lf_2015 = " %20.6f f61
* f62 = named_2016; expected 15.0
quietly summarize value if role == "named2016"
scalar f62 = r(N)
display "named_2016 = " %20.6f f62
* f63 = hu_2016; expected 7.0
quietly summarize value if role == "hu2016"
scalar f63 = r(N)
display "hu_2016 = " %20.6f f63
* f64 = major_2016; expected 4.0
quietly summarize value if role == "major2016"
scalar f64 = r(N)
display "major_2016 = " %20.6f f64
* f65 = lf_2016; expected 4.0
quietly summarize value if role == "lf2016"
scalar f65 = r(N)
display "lf_2016 = " %20.6f f65
* f66 = named_2017; expected 17.0
quietly summarize value if role == "named2017"
scalar f66 = r(N)
display "named_2017 = " %20.6f f66
* f67 = hu_2017; expected 10.0
quietly summarize value if role == "hu2017"
scalar f67 = r(N)
display "hu_2017 = " %20.6f f67
* f68 = major_2017; expected 6.0
quietly summarize value if role == "major2017"
scalar f68 = r(N)
display "major_2017 = " %20.6f f68
* f69 = lf_2017; expected 6.0
quietly summarize value if role == "lf2017"
scalar f69 = r(N)
display "lf_2017 = " %20.6f f69
* f70 = named_2018; expected 15.0
quietly summarize value if role == "named2018"
scalar f70 = r(N)
display "named_2018 = " %20.6f f70
* f71 = hu_2018; expected 8.0
quietly summarize value if role == "hu2018"
scalar f71 = r(N)
display "hu_2018 = " %20.6f f71
* f72 = major_2018; expected 2.0
quietly summarize value if role == "major2018"
scalar f72 = r(N)
display "major_2018 = " %20.6f f72
* f73 = lf_2018; expected 2.0
quietly summarize value if role == "lf2018"
scalar f73 = r(N)
display "lf_2018 = " %20.6f f73
* f74 = named_2019; expected 18.0
quietly summarize value if role == "named2019"
scalar f74 = r(N)
display "named_2019 = " %20.6f f74
* f75 = hu_2019; expected 6.0
quietly summarize value if role == "hu2019"
scalar f75 = r(N)
display "hu_2019 = " %20.6f f75
* f76 = major_2019; expected 3.0
quietly summarize value if role == "major2019"
scalar f76 = r(N)
display "major_2019 = " %20.6f f76
* f77 = lf_2019; expected 2.0
quietly summarize value if role == "lf2019"
scalar f77 = r(N)
display "lf_2019 = " %20.6f f77
* f78 = named_2020; expected 30.0
quietly summarize value if role == "named2020"
scalar f78 = r(N)
display "named_2020 = " %20.6f f78
* f79 = hu_2020; expected 14.0
quietly summarize value if role == "hu2020"
scalar f79 = r(N)
display "hu_2020 = " %20.6f f79
* f80 = major_2020; expected 7.0
quietly summarize value if role == "major2020"
scalar f80 = r(N)
display "major_2020 = " %20.6f f80
* f81 = lf_2020; expected 11.0
quietly summarize value if role == "lf2020"
scalar f81 = r(N)
display "lf_2020 = " %20.6f f81
* f82 = named_2021; expected 21.0
quietly summarize value if role == "named2021"
scalar f82 = r(N)
display "named_2021 = " %20.6f f82
* f83 = hu_2021; expected 7.0
quietly summarize value if role == "hu2021"
scalar f83 = r(N)
display "hu_2021 = " %20.6f f83
* f84 = major_2021; expected 4.0
quietly summarize value if role == "major2021"
scalar f84 = r(N)
display "major_2021 = " %20.6f f84
* f85 = lf_2021; expected 4.0
quietly summarize value if role == "lf2021"
scalar f85 = r(N)
display "lf_2021 = " %20.6f f85
* f86 = named_2022; expected 14.0
quietly summarize value if role == "named2022"
scalar f86 = r(N)
display "named_2022 = " %20.6f f86
* f87 = hu_2022; expected 9.0
quietly summarize value if role == "hu2022"
scalar f87 = r(N)
display "hu_2022 = " %20.6f f87
* f88 = major_2022; expected 3.0
quietly summarize value if role == "major2022"
scalar f88 = r(N)
display "major_2022 = " %20.6f f88
* f89 = lf_2022; expected 5.0
quietly summarize value if role == "lf2022"
scalar f89 = r(N)
display "lf_2022 = " %20.6f f89
* f90 = named_2023; expected 20.0
quietly summarize value if role == "named2023"
scalar f90 = r(N)
display "named_2023 = " %20.6f f90
* f91 = hu_2023; expected 7.0
quietly summarize value if role == "hu2023"
scalar f91 = r(N)
display "hu_2023 = " %20.6f f91
* f92 = major_2023; expected 3.0
quietly summarize value if role == "major2023"
scalar f92 = r(N)
display "major_2023 = " %20.6f f92
* f93 = lf_2023; expected 2.0
quietly summarize value if role == "lf2023"
scalar f93 = r(N)
display "lf_2023 = " %20.6f f93
* f94 = named_2024; expected 18.0
quietly summarize value if role == "named2024"
scalar f94 = r(N)
display "named_2024 = " %20.6f f94
* f95 = hu_2024; expected 11.0
quietly summarize value if role == "hu2024"
scalar f95 = r(N)
display "hu_2024 = " %20.6f f95
* f96 = major_2024; expected 5.0
quietly summarize value if role == "major2024"
scalar f96 = r(N)
display "major_2024 = " %20.6f f96
* f97 = lf_2024; expected 8.0
quietly summarize value if role == "lf2024"
scalar f97 = r(N)
display "lf_2024 = " %20.6f f97
* f98 = named_2025; expected 13.0
quietly summarize value if role == "named2025"
scalar f98 = r(N)
display "named_2025 = " %20.6f f98
* f99 = hu_2025; expected 5.0
quietly summarize value if role == "hu2025"
scalar f99 = r(N)
display "hu_2025 = " %20.6f f99
* f100 = major_2025; expected 4.0
quietly summarize value if role == "major2025"
scalar f100 = r(N)
display "major_2025 = " %20.6f f100
* f101 = lf_2025; expected 1.0
quietly summarize value if role == "lf2025"
scalar f101 = r(N)
display "lf_2025 = " %20.6f f101
