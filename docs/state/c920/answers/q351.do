* Reprint the figures of question q351 of chain 920 from q351.csv (Stata; not run here).
* How much of the uranium America's reactors burn comes from American mines?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q351.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us_2003; expected 10200000.0
quietly summarize value if role == "us_origin_2003"
assert r(N) == 1
scalar f1 = r(mean)
display "us_2003 = " %20.6f f1
* f2 = total_2003; expected 56552000.0
quietly summarize value if role == "total_2003"
assert r(N) == 1
scalar f2 = r(mean)
display "total_2003 = " %20.6f f2
* f3 = us_share_2003; expected 18.036497382939594
scalar f3 = f1/f2*100
display "us_share_2003 = " %20.6f f3
* f4 = us_2004; expected 12342000.0
quietly summarize value if role == "us_origin_2004"
assert r(N) == 1
scalar f4 = r(mean)
display "us_2004 = " %20.6f f4
* f5 = total_2004; expected 64102000.00000001
quietly summarize value if role == "total_2004"
assert r(N) == 1
scalar f5 = r(mean)
display "total_2004 = " %20.6f f5
* f6 = us_share_2004; expected 19.253689432467002
scalar f6 = f4/f5*100
display "us_share_2004 = " %20.6f f6
* f7 = us_2005; expected 11007000.0
quietly summarize value if role == "us_origin_2005"
assert r(N) == 1
scalar f7 = r(mean)
display "us_2005 = " %20.6f f7
* f8 = total_2005; expected 65748999.99999999
quietly summarize value if role == "total_2005"
assert r(N) == 1
scalar f8 = r(mean)
display "total_2005 = " %20.6f f8
* f9 = us_share_2005; expected 16.740939025688604
scalar f9 = f7/f8*100
display "us_share_2005 = " %20.6f f9
* f10 = us_2006; expected 10807000.0
quietly summarize value if role == "us_origin_2006"
assert r(N) == 1
scalar f10 = r(mean)
display "us_2006 = " %20.6f f10
* f11 = total_2006; expected 66539000.0
quietly summarize value if role == "total_2006"
assert r(N) == 1
scalar f11 = r(mean)
display "total_2006 = " %20.6f f11
* f12 = us_share_2006; expected 16.241602669111348
scalar f12 = f10/f11*100
display "us_share_2006 = " %20.6f f12
* f13 = us_2007; expected 3973000.0
quietly summarize value if role == "us_origin_2007"
assert r(N) == 1
scalar f13 = r(mean)
display "us_2007 = " %20.6f f13
* f14 = total_2007; expected 50983000.0
quietly summarize value if role == "total_2007"
assert r(N) == 1
scalar f14 = r(mean)
display "total_2007 = " %20.6f f14
* f15 = us_share_2007; expected 7.7927936763234795
scalar f15 = f13/f14*100
display "us_share_2007 = " %20.6f f15
* f16 = us_2008; expected 7720000.0
quietly summarize value if role == "us_origin_2008"
assert r(N) == 1
scalar f16 = r(mean)
display "us_2008 = " %20.6f f16
* f17 = total_2008; expected 53353000.0
quietly summarize value if role == "total_2008"
assert r(N) == 1
scalar f17 = r(mean)
display "total_2008 = " %20.6f f17
* f18 = us_share_2008; expected 14.469664311285213
scalar f18 = f16/f17*100
display "us_share_2008 = " %20.6f f18
* f19 = us_2009; expected 7053000.0
quietly summarize value if role == "us_origin_2009"
assert r(N) == 1
scalar f19 = r(mean)
display "us_2009 = " %20.6f f19
* f20 = total_2009; expected 49830000.0
quietly summarize value if role == "total_2009"
assert r(N) == 1
scalar f20 = r(mean)
display "total_2009 = " %20.6f f20
* f21 = us_share_2009; expected 14.154124021673692
scalar f21 = f19/f20*100
display "us_share_2009 = " %20.6f f21
* f22 = us_2010; expected 3687000.0
quietly summarize value if role == "us_origin_2010"
assert r(N) == 1
scalar f22 = r(mean)
display "us_2010 = " %20.6f f22
* f23 = total_2010; expected 46582000.0
quietly summarize value if role == "total_2010"
assert r(N) == 1
scalar f23 = r(mean)
display "total_2010 = " %20.6f f23
* f24 = us_share_2010; expected 7.91507449229316
scalar f24 = f22/f23*100
display "us_share_2010 = " %20.6f f24
* f25 = us_2011; expected 5205000.0
quietly summarize value if role == "us_origin_2011"
assert r(N) == 1
scalar f25 = r(mean)
display "us_2011 = " %20.6f f25
* f26 = total_2011; expected 54831000.0
quietly summarize value if role == "total_2011"
assert r(N) == 1
scalar f26 = r(mean)
display "total_2011 = " %20.6f f26
* f27 = us_share_2011; expected 9.492805164961426
scalar f27 = f25/f26*100
display "us_share_2011 = " %20.6f f27
* f28 = us_2012; expected 9807000.0
quietly summarize value if role == "us_origin_2012"
assert r(N) == 1
scalar f28 = r(mean)
display "us_2012 = " %20.6f f28
* f29 = total_2012; expected 57520000.0
quietly summarize value if role == "total_2012"
assert r(N) == 1
scalar f29 = r(mean)
display "total_2012 = " %20.6f f29
* f30 = us_share_2012; expected 17.049721835883172
scalar f30 = f28/f29*100
display "us_share_2012 = " %20.6f f30
* f31 = us_2013; expected 9484000.0
quietly summarize value if role == "us_origin_2013"
assert r(N) == 1
scalar f31 = r(mean)
display "us_2013 = " %20.6f f31
* f32 = total_2013; expected 57403000.0
quietly summarize value if role == "total_2013"
assert r(N) == 1
scalar f32 = r(mean)
display "total_2013 = " %20.6f f32
* f33 = us_share_2013; expected 16.52178457571904
scalar f33 = f31/f32*100
display "us_share_2013 = " %20.6f f33
* f34 = us_2014; expected 3316000.0
quietly summarize value if role == "us_origin_2014"
assert r(N) == 1
scalar f34 = r(mean)
display "us_2014 = " %20.6f f34
* f35 = total_2014; expected 53349000.0
quietly summarize value if role == "total_2014"
assert r(N) == 1
scalar f35 = r(mean)
display "total_2014 = " %20.6f f35
* f36 = us_share_2014; expected 6.215674145719695
scalar f36 = f34/f35*100
display "us_share_2014 = " %20.6f f36
* f37 = us_2015; expected 3400000.0
quietly summarize value if role == "us_origin_2015"
assert r(N) == 1
scalar f37 = r(mean)
display "us_2015 = " %20.6f f37
* f38 = total_2015; expected 56500000.0
quietly summarize value if role == "total_2015"
assert r(N) == 1
scalar f38 = r(mean)
display "total_2015 = " %20.6f f38
* f39 = us_share_2015; expected 6.017699115044247
scalar f39 = f37/f38*100
display "us_share_2015 = " %20.6f f39
* f40 = us_2016; expected 5400000.0
quietly summarize value if role == "us_origin_2016"
assert r(N) == 1
scalar f40 = r(mean)
display "us_2016 = " %20.6f f40
* f41 = total_2016; expected 50600000.0
quietly summarize value if role == "total_2016"
assert r(N) == 1
scalar f41 = r(mean)
display "total_2016 = " %20.6f f41
* f42 = us_share_2016; expected 10.67193675889328
scalar f42 = f40/f41*100
display "us_share_2016 = " %20.6f f42
* f43 = us_2017; expected 2900000.0
quietly summarize value if role == "us_origin_2017"
assert r(N) == 1
scalar f43 = r(mean)
display "us_2017 = " %20.6f f43
* f44 = total_2017; expected 43000000.0
quietly summarize value if role == "total_2017"
assert r(N) == 1
scalar f44 = r(mean)
display "total_2017 = " %20.6f f44
* f45 = us_share_2017; expected 6.744186046511628
scalar f45 = f43/f44*100
display "us_share_2017 = " %20.6f f45
* f46 = us_2018; expected 3900000.0
quietly summarize value if role == "us_origin_2018"
assert r(N) == 1
scalar f46 = r(mean)
display "us_2018 = " %20.6f f46
* f47 = total_2018; expected 40300000.0
quietly summarize value if role == "total_2018"
assert r(N) == 1
scalar f47 = r(mean)
display "total_2018 = " %20.6f f47
* f48 = us_share_2018; expected 9.67741935483871
scalar f48 = f46/f47*100
display "us_share_2018 = " %20.6f f48
* f49 = us_2021; expected 2500000.0
quietly summarize value if role == "us_origin_2021"
assert r(N) == 1
scalar f49 = r(mean)
display "us_2021 = " %20.6f f49
* f50 = total_2021; expected 46700000.0
quietly summarize value if role == "total_2021"
assert r(N) == 1
scalar f50 = r(mean)
display "total_2021 = " %20.6f f50
* f51 = us_share_2021; expected 5.353319057815846
scalar f51 = f49/f50*100
display "us_share_2021 = " %20.6f f51
* f52 = us_2023; expected 2400000.0
quietly summarize value if role == "us_origin_2023"
assert r(N) == 1
scalar f52 = r(mean)
display "us_2023 = " %20.6f f52
* f53 = total_2023; expected 51600000.0
quietly summarize value if role == "total_2023"
assert r(N) == 1
scalar f53 = r(mean)
display "total_2023 = " %20.6f f53
* f54 = us_share_2023; expected 4.651162790697675
scalar f54 = f52/f53*100
display "us_share_2023 = " %20.6f f54
* f55 = us_2024; expected 4300000.0
quietly summarize value if role == "us_origin_2024"
assert r(N) == 1
scalar f55 = r(mean)
display "us_2024 = " %20.6f f55
* f56 = total_2024; expected 55900000.0
quietly summarize value if role == "total_2024"
assert r(N) == 1
scalar f56 = r(mean)
display "total_2024 = " %20.6f f56
* f57 = us_share_2024; expected 7.6923076923076925
scalar f57 = f55/f56*100
display "us_share_2024 = " %20.6f f57
* f58 = us_2025; expected 3400000.0
quietly summarize value if role == "us_origin_2025"
assert r(N) == 1
scalar f58 = r(mean)
display "us_2025 = " %20.6f f58
* f59 = total_2025; expected 46900000.0
quietly summarize value if role == "total_2025"
assert r(N) == 1
scalar f59 = r(mean)
display "total_2025 = " %20.6f f59
* f60 = us_share_2025; expected 7.249466950959488
scalar f60 = f58/f59*100
display "us_share_2025 = " %20.6f f60
