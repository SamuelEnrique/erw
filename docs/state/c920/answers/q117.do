* Reprint the figures of question q117 of chain 920 from q117.csv (Stata; not run here).
* What share of the world's oil does the United States produce?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q117.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = us; expected 24050.4715
quietly summarize value if role == "us"
scalar f1 = r(mean)
display "us = " %20.6f f1
* f2 = sa; expected 9429.544639656668
quietly summarize value if role == "sa"
scalar f2 = r(mean)
display "sa = " %20.6f f2
* f3 = ru; expected 10502.665882358619
quietly summarize value if role == "ru"
scalar f3 = r(mean)
display "ru = " %20.6f f3
* f4 = world; expected 100159.09591241721
quietly summarize value if role == "world"
scalar f4 = r(mean)
display "world = " %20.6f f4
* f5 = us_crude; expected 13711.606166666666
quietly summarize value if role == "us_crude"
scalar f5 = r(mean)
display "us_crude = " %20.6f f5
* f6 = sa_crude; expected 8148.333333333333
quietly summarize value if role == "sa_crude"
scalar f6 = r(mean)
display "sa_crude = " %20.6f f6
* f7 = ru_crude; expected 9850.837492908524
quietly summarize value if role == "ru_crude"
scalar f7 = r(mean)
display "ru_crude = " %20.6f f7
* f8 = world_crude; expected 79261.80776827068
quietly summarize value if role == "world_crude"
scalar f8 = r(mean)
display "world_crude = " %20.6f f8
* f9 = us_share; expected 24.012268961603464
scalar f9 = f1/f4*100
display "us_share = " %20.6f f9
* f10 = sa_share; expected 9.414566449264086
scalar f10 = f2/f4*100
display "sa_share = " %20.6f f10
* f11 = ru_share; expected 10.485983111850905
scalar f11 = f3/f4*100
display "ru_share = " %20.6f f11
* f12 = us_over_sa; expected 2.5505443177875113
scalar f12 = f1/f2
display "us_over_sa = " %20.6f f12
* f13 = months; expected 6.0
quietly summarize value if role == "us"
scalar f13 = r(N)
display "months = " %20.6f f13
* f14 = us2005; expected 8329.053416666668
quietly summarize value if role == "us2005"
scalar f14 = r(mean)
display "us2005 = " %20.6f f14
* f15 = us2006; expected 8313.49575
quietly summarize value if role == "us2006"
scalar f15 = r(mean)
display "us2006 = " %20.6f f15
* f16 = us2007; expected 8465.2955
quietly summarize value if role == "us2007"
scalar f16 = r(mean)
display "us2007 = " %20.6f f16
* f17 = us2008; expected 8561.615416666667
quietly summarize value if role == "us2008"
scalar f17 = r(mean)
display "us2008 = " %20.6f f17
* f18 = us2009; expected 9135.07875
quietly summarize value if role == "us2009"
scalar f18 = r(mean)
display "us2009 = " %20.6f f18
* f19 = us2010; expected 9698.19875
quietly summarize value if role == "us2010"
scalar f19 = r(mean)
display "us2010 = " %20.6f f19
* f20 = us2011; expected 10146.32775
quietly summarize value if role == "us2011"
scalar f20 = r(mean)
display "us2011 = " %20.6f f20
* f21 = us2012; expected 11141.908916666667
quietly summarize value if role == "us2012"
scalar f21 = r(mean)
display "us2012 = " %20.6f f21
* f22 = us2013; expected 12391.863916666667
quietly summarize value if role == "us2013"
scalar f22 = r(mean)
display "us2013 = " %20.6f f22
* f23 = us2014; expected 14151.891000000001
quietly summarize value if role == "us2014"
scalar f23 = r(mean)
display "us2014 = " %20.6f f23
* f24 = us2015; expected 15154.035166666667
quietly summarize value if role == "us2015"
scalar f24 = r(mean)
display "us2015 = " %20.6f f24
* f25 = us2016; expected 14849.176416666667
quietly summarize value if role == "us2016"
scalar f25 = r(mean)
display "us2016 = " %20.6f f25
* f26 = us2017; expected 15670.968083333333
quietly summarize value if role == "us2017"
scalar f26 = r(mean)
display "us2017 = " %20.6f f26
* f27 = us2018; expected 17903.4105
quietly summarize value if role == "us2018"
scalar f27 = r(mean)
display "us2018 = " %20.6f f27
* f28 = us2019; expected 19467.50575
quietly summarize value if role == "us2019"
scalar f28 = r(mean)
display "us2019 = " %20.6f f28
* f29 = us2020; expected 18614.207666666665
quietly summarize value if role == "us2020"
scalar f29 = r(mean)
display "us2020 = " %20.6f f29
* f30 = us2021; expected 19030.244166666667
quietly summarize value if role == "us2021"
scalar f30 = r(mean)
display "us2021 = " %20.6f f30
* f31 = us2022; expected 20411.705916666666
quietly summarize value if role == "us2022"
scalar f31 = r(mean)
display "us2022 = " %20.6f f31
* f32 = us2023; expected 22005.3435
quietly summarize value if role == "us2023"
scalar f32 = r(mean)
display "us2023 = " %20.6f f32
* f33 = us2024; expected 22876.06983333333
quietly summarize value if role == "us2024"
scalar f33 = r(mean)
display "us2024 = " %20.6f f33
* f34 = us2025; expected 23725.332666666665
quietly summarize value if role == "us2025"
scalar f34 = r(mean)
display "us2025 = " %20.6f f34
* f35 = sa2005; expected 10933.226
quietly summarize value if role == "sa2005"
scalar f35 = r(mean)
display "sa2005 = " %20.6f f35
* f36 = sa2006; expected 10775.569333333335
quietly summarize value if role == "sa2006"
scalar f36 = r(mean)
display "sa2006 = " %20.6f f36
* f37 = sa2007; expected 10303.246666666666
quietly summarize value if role == "sa2007"
scalar f37 = r(mean)
display "sa2007 = " %20.6f f37
* f38 = sa2008; expected 11427.640399999998
quietly summarize value if role == "sa2008"
scalar f38 = r(mean)
display "sa2008 = " %20.6f f38
* f39 = sa2009; expected 10312.868033333334
quietly summarize value if role == "sa2009"
scalar f39 = r(mean)
display "sa2009 = " %20.6f f39
* f40 = sa2010; expected 9748.184682166668
quietly summarize value if role == "sa2010"
scalar f40 = r(mean)
display "sa2010 = " %20.6f f40
* f41 = sa2011; expected 11016.667307366666
quietly summarize value if role == "sa2011"
scalar f41 = r(mean)
display "sa2011 = " %20.6f f41
* f42 = sa2012; expected 11491.282291033334
quietly summarize value if role == "sa2012"
scalar f42 = r(mean)
display "sa2012 = " %20.6f f42
* f43 = sa2013; expected 11269.0261694
quietly summarize value if role == "sa2013"
scalar f43 = r(mean)
display "sa2013 = " %20.6f f43
* f44 = sa2014; expected 11334.604687233334
quietly summarize value if role == "sa2014"
scalar f44 = r(mean)
display "sa2014 = " %20.6f f44
* f45 = sa2015; expected 11760.683820433333
quietly summarize value if role == "sa2015"
scalar f45 = r(mean)
display "sa2015 = " %20.6f f45
* f46 = sa2016; expected 12169.315500000002
quietly summarize value if role == "sa2016"
scalar f46 = r(mean)
display "sa2016 = " %20.6f f46
* f47 = sa2017; expected 12108.596366666665
quietly summarize value if role == "sa2017"
scalar f47 = r(mean)
display "sa2017 = " %20.6f f47
* f48 = sa2018; expected 12415.691966666665
quietly summarize value if role == "sa2018"
scalar f48 = r(mean)
display "sa2018 = " %20.6f f48
* f49 = sa2019; expected 11759.933466666667
quietly summarize value if role == "sa2019"
scalar f49 = r(mean)
display "sa2019 = " %20.6f f49
* f50 = sa2020; expected 11117.416866666666
quietly summarize value if role == "sa2020"
scalar f50 = r(mean)
display "sa2020 = " %20.6f f50
* f51 = sa2021; expected 10956.091504962293
quietly summarize value if role == "sa2021"
scalar f51 = r(mean)
display "sa2021 = " %20.6f f51
* f52 = sa2022; expected 12346.746142222924
quietly summarize value if role == "sa2022"
scalar f52 = r(mean)
display "sa2022 = " %20.6f f52
* f53 = sa2023; expected 11418.572773054335
quietly summarize value if role == "sa2023"
scalar f53 = r(mean)
display "sa2023 = " %20.6f f53
* f54 = sa2024; expected 10871.540200872083
quietly summarize value if role == "sa2024"
scalar f54 = r(mean)
display "sa2024 = " %20.6f f54
* f55 = sa2025; expected 11211.995985192834
quietly summarize value if role == "sa2025"
scalar f55 = r(mean)
display "sa2025 = " %20.6f f55
* f56 = ru2005; expected 9646.390666666666
quietly summarize value if role == "ru2005"
scalar f56 = r(mean)
display "ru2005 = " %20.6f f56
* f57 = ru2006; expected 9733.10125
quietly summarize value if role == "ru2006"
scalar f57 = r(mean)
display "ru2006 = " %20.6f f57
* f58 = ru2007; expected 10037.687083333332
quietly summarize value if role == "ru2007"
scalar f58 = r(mean)
display "ru2007 = " %20.6f f58
* f59 = ru2008; expected 9874.219333333333
quietly summarize value if role == "ru2008"
scalar f59 = r(mean)
display "ru2008 = " %20.6f f59
* f60 = ru2009; expected 10046.600166666665
quietly summarize value if role == "ru2009"
scalar f60 = r(mean)
display "ru2009 = " %20.6f f60
* f61 = ru2010; expected 10288.008433333333
quietly summarize value if role == "ru2010"
scalar f61 = r(mean)
display "ru2010 = " %20.6f f61
* f62 = ru2011; expected 10407.8822
quietly summarize value if role == "ru2011"
scalar f62 = r(mean)
display "ru2011 = " %20.6f f62
* f63 = ru2012; expected 10596.086466666666
quietly summarize value if role == "ru2012"
scalar f63 = r(mean)
display "ru2012 = " %20.6f f63
* f64 = ru2013; expected 10765.117
quietly summarize value if role == "ru2013"
scalar f64 = r(mean)
display "ru2013 = " %20.6f f64
* f65 = ru2014; expected 10853.319366666668
quietly summarize value if role == "ru2014"
scalar f65 = r(mean)
display "ru2014 = " %20.6f f65
* f66 = ru2015; expected 11033.9029
quietly summarize value if role == "ru2015"
scalar f66 = r(mean)
display "ru2015 = " %20.6f f66
* f67 = ru2016; expected 11245.220433333334
quietly summarize value if role == "ru2016"
scalar f67 = r(mean)
display "ru2016 = " %20.6f f67
* f68 = ru2017; expected 11230.126537411808
quietly summarize value if role == "ru2017"
scalar f68 = r(mean)
display "ru2017 = " %20.6f f68
* f69 = ru2018; expected 11383.192740377
quietly summarize value if role == "ru2018"
scalar f69 = r(mean)
display "ru2018 = " %20.6f f69
* f70 = ru2019; expected 11474.150192918167
quietly summarize value if role == "ru2019"
scalar f70 = r(mean)
display "ru2019 = " %20.6f f70
* f71 = ru2020; expected 10500.406890223649
quietly summarize value if role == "ru2020"
scalar f71 = r(mean)
display "ru2020 = " %20.6f f71
* f72 = ru2021; expected 10774.575388185012
quietly summarize value if role == "ru2021"
scalar f72 = r(mean)
display "ru2021 = " %20.6f f72
* f73 = ru2022; expected 10979.745858457476
quietly summarize value if role == "ru2022"
scalar f73 = r(mean)
display "ru2022 = " %20.6f f73
* f74 = ru2023; expected 10909.490369550129
quietly summarize value if role == "ru2023"
scalar f74 = r(mean)
display "ru2023 = " %20.6f f74
* f75 = ru2024; expected 10533.967754090148
quietly summarize value if role == "ru2024"
scalar f75 = r(mean)
display "ru2024 = " %20.6f f75
* f76 = ru2025; expected 10534.20098540947
quietly summarize value if role == "ru2025"
scalar f76 = r(mean)
display "ru2025 = " %20.6f f76
* f77 = us_crude_share; expected 17.299133785534934
scalar f77 = f5/f8*100
display "us_crude_share = " %20.6f f77
* f78 = sa_crude_share; expected 10.28027692373072
scalar f78 = f6/f8*100
display "sa_crude_share = " %20.6f f78
* f79 = ru_crude_share; expected 12.4282271251097
scalar f79 = f7/f8*100
display "ru_crude_share = " %20.6f f79
* f80 = us_over_sa_crude; expected 1.6827497852321538
scalar f80 = f5/f6
display "us_over_sa_crude = " %20.6f f80
