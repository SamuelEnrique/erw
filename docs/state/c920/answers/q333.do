* Reprint the figures of question q333 of chain 920 from q333.csv (Stata; not run here).
* Does the country now burn more natural gas in summer than in winter, and has that changed since 2010?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q333.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = w_2002; expected 6850263.0
quietly summarize value if role == "w2002"
scalar f1 = r(sum)
display "w_2002 = " %20.6f f1
* f2 = s_2002; expected 5065520.0
quietly summarize value if role == "s2002"
scalar f2 = r(sum)
display "s_2002 = " %20.6f f2
* f3 = ep_2002; expected 2002420.0
quietly summarize value if role == "ep2002"
scalar f3 = r(sum)
display "ep_2002 = " %20.6f f3
* f4 = s_over_w_2002; expected 0.739463579719494
scalar f4 = f2/f1
display "s_over_w_2002 = " %20.6f f4
* f5 = ep_share_s_2002; expected 39.53039372068415
scalar f5 = f3/f2*100
display "ep_share_s_2002 = " %20.6f f5
* f6 = w_2003; expected 7579755.0
quietly summarize value if role == "w2003"
scalar f6 = r(sum)
display "w_2003 = " %20.6f f6
* f7 = s_2003; expected 4620433.0
quietly summarize value if role == "s2003"
scalar f7 = r(sum)
display "s_2003 = " %20.6f f7
* f8 = ep_2003; expected 1749381.0
quietly summarize value if role == "ep2003"
scalar f8 = r(sum)
display "ep_2003 = " %20.6f f8
* f9 = s_over_w_2003; expected 0.6095755073877718
scalar f9 = f7/f6
display "s_over_w_2003 = " %20.6f f9
* f10 = ep_share_s_2003; expected 37.86184108718815
scalar f10 = f8/f7*100
display "ep_share_s_2003 = " %20.6f f10
* f11 = w_2004; expected 7450590.0
quietly summarize value if role == "w2004"
scalar f11 = r(sum)
display "w_2004 = " %20.6f f11
* f12 = s_2004; expected 4646579.0
quietly summarize value if role == "s2004"
scalar f12 = r(sum)
display "s_2004 = " %20.6f f12
* f13 = ep_2004; expected 1747112.0
quietly summarize value if role == "ep2004"
scalar f13 = r(sum)
display "ep_2004 = " %20.6f f13
* f14 = s_over_w_2004; expected 0.6236524892659507
scalar f14 = f12/f11
display "s_over_w_2004 = " %20.6f f14
* f15 = ep_share_s_2004; expected 37.59996332785905
scalar f15 = f13/f12*100
display "ep_share_s_2004 = " %20.6f f15
* f16 = w_2005; expected 7132574.0
quietly summarize value if role == "w2005"
scalar f16 = r(sum)
display "w_2005 = " %20.6f f16
* f17 = s_2005; expected 4915833.0
quietly summarize value if role == "s2005"
scalar f17 = r(sum)
display "s_2005 = " %20.6f f17
* f18 = ep_2005; expected 2162430.0
quietly summarize value if role == "ep2005"
scalar f18 = r(sum)
display "ep_2005 = " %20.6f f18
* f19 = s_over_w_2005; expected 0.6892088326037696
scalar f19 = f17/f16
display "s_over_w_2005 = " %20.6f f19
* f20 = ep_share_s_2005; expected 43.989085878222475
scalar f20 = f18/f17*100
display "ep_share_s_2005 = " %20.6f f20
* f21 = w_2006; expected 6636006.0
quietly summarize value if role == "w2006"
scalar f21 = r(sum)
display "w_2006 = " %20.6f f21
* f22 = s_2006; expected 5061295.0
quietly summarize value if role == "s2006"
scalar f22 = r(sum)
display "s_2006 = " %20.6f f22
* f23 = ep_2006; expected 2333388.0
quietly summarize value if role == "ep2006"
scalar f23 = r(sum)
display "ep_2006 = " %20.6f f23
* f24 = s_over_w_2006; expected 0.7627019927347866
scalar f24 = f22/f21
display "s_over_w_2006 = " %20.6f f24
* f25 = ep_share_s_2006; expected 46.10258836918219
scalar f25 = f23/f22*100
display "ep_share_s_2006 = " %20.6f f25
* f26 = w_2007; expected 7165371.0
quietly summarize value if role == "w2007"
scalar f26 = r(sum)
display "w_2007 = " %20.6f f26
* f27 = s_2007; expected 5111245.0
quietly summarize value if role == "s2007"
scalar f27 = r(sum)
display "s_2007 = " %20.6f f27
* f28 = ep_2007; expected 2358421.0
quietly summarize value if role == "ep2007"
scalar f28 = r(sum)
display "ep_2007 = " %20.6f f28
* f29 = s_over_w_2007; expected 0.7133259394384464
scalar f29 = f27/f26
display "s_over_w_2007 = " %20.6f f29
* f30 = ep_share_s_2007; expected 46.14181085038968
scalar f30 = f28/f27*100
display "ep_share_s_2007 = " %20.6f f30
* f31 = w_2008; expected 7636545.0
quietly summarize value if role == "w2008"
scalar f31 = r(sum)
display "w_2008 = " %20.6f f31
* f32 = s_2008; expected 4995814.0
quietly summarize value if role == "s2008"
scalar f32 = r(sum)
display "s_2008 = " %20.6f f32
* f33 = ep_2008; expected 2210421.0
quietly summarize value if role == "ep2008"
scalar f33 = r(sum)
display "ep_2008 = " %20.6f f33
* f34 = s_over_w_2008; expected 0.654198200887967
scalar f34 = f32/f31
display "s_over_w_2008 = " %20.6f f34
* f35 = ep_share_s_2008; expected 44.24546230103843
scalar f35 = f33/f32*100
display "ep_share_s_2008 = " %20.6f f35
* f36 = w_2009; expected 7461956.0
quietly summarize value if role == "w2009"
scalar f36 = r(sum)
display "w_2009 = " %20.6f f36
* f37 = s_2009; expected 4922292.0
quietly summarize value if role == "s2009"
scalar f37 = r(sum)
display "s_2009 = " %20.6f f37
* f38 = ep_2009; expected 2261131.0
quietly summarize value if role == "ep2009"
scalar f38 = r(sum)
display "ep_2009 = " %20.6f f38
* f39 = s_over_w_2009; expected 0.6596517052633385
scalar f39 = f37/f36
display "s_over_w_2009 = " %20.6f f39
* f40 = ep_share_s_2009; expected 45.93654744578339
scalar f40 = f38/f37*100
display "ep_share_s_2009 = " %20.6f f40
* f41 = w_2010; expected 7782602.0
quietly summarize value if role == "w2010"
scalar f41 = r(sum)
display "w_2010 = " %20.6f f41
* f42 = s_2010; expected 5354269.0
quietly summarize value if role == "s2010"
scalar f42 = r(sum)
display "s_2010 = " %20.6f f42
* f43 = ep_2010; expected 2545849.0
quietly summarize value if role == "ep2010"
scalar f43 = r(sum)
display "ep_2010 = " %20.6f f43
* f44 = s_over_w_2010; expected 0.6879792902168195
scalar f44 = f42/f41
display "s_over_w_2010 = " %20.6f f44
* f45 = ep_share_s_2010; expected 47.548021961541345
scalar f45 = f43/f42*100
display "ep_share_s_2010 = " %20.6f f45
* f46 = w_2011; expected 8055097.0
quietly summarize value if role == "w2011"
scalar f46 = r(sum)
display "w_2011 = " %20.6f f46
* f47 = s_2011; expected 5439632.0
quietly summarize value if role == "s2011"
scalar f47 = r(sum)
display "s_2011 = " %20.6f f47
* f48 = ep_2011; expected 2559438.0
quietly summarize value if role == "ep2011"
scalar f48 = r(sum)
display "ep_2011 = " %20.6f f48
* f49 = s_over_w_2011; expected 0.6753031031159525
scalar f49 = f47/f46
display "s_over_w_2011 = " %20.6f f49
* f50 = ep_share_s_2011; expected 47.0516755545228
scalar f50 = f48/f47*100
display "ep_share_s_2011 = " %20.6f f50
* f51 = w_2012; expected 7798712.0
quietly summarize value if role == "w2012"
scalar f51 = r(sum)
display "w_2012 = " %20.6f f51
* f52 = s_2012; expected 5946944.0
quietly summarize value if role == "s2012"
scalar f52 = r(sum)
display "s_2012 = " %20.6f f52
* f53 = ep_2012; expected 2965507.0
quietly summarize value if role == "ep2012"
scalar f53 = r(sum)
display "ep_2012 = " %20.6f f53
* f54 = s_over_w_2012; expected 0.7625546372272755
scalar f54 = f52/f51
display "s_over_w_2012 = " %20.6f f54
* f55 = ep_share_s_2012; expected 49.866065663305385
scalar f55 = f53/f52*100
display "ep_share_s_2012 = " %20.6f f55
* f56 = w_2013; expected 7949847.0
quietly summarize value if role == "w2013"
scalar f56 = r(sum)
display "w_2013 = " %20.6f f56
* f57 = s_2013; expected 5596626.0
quietly summarize value if role == "s2013"
scalar f57 = r(sum)
display "s_2013 = " %20.6f f57
* f58 = ep_2013; expected 2548804.0
quietly summarize value if role == "ep2013"
scalar f58 = r(sum)
display "ep_2013 = " %20.6f f58
* f59 = s_over_w_2013; expected 0.70399166172632
scalar f59 = f57/f56
display "s_over_w_2013 = " %20.6f f59
* f60 = ep_share_s_2013; expected 45.54179607499233
scalar f60 = f58/f57*100
display "ep_share_s_2013 = " %20.6f f60
* f61 = w_2014; expected 8866195.0
quietly summarize value if role == "w2014"
scalar f61 = r(sum)
display "w_2014 = " %20.6f f61
* f62 = s_2014; expected 5559429.0
quietly summarize value if role == "s2014"
scalar f62 = r(sum)
display "s_2014 = " %20.6f f62
* f63 = ep_2014; expected 2461859.0
quietly summarize value if role == "ep2014"
scalar f63 = r(sum)
display "ep_2014 = " %20.6f f63
* f64 = s_over_w_2014; expected 0.6270366261964687
scalar f64 = f62/f61
display "s_over_w_2014 = " %20.6f f64
* f65 = ep_share_s_2014; expected 44.28258729448654
scalar f65 = f63/f62*100
display "ep_share_s_2014 = " %20.6f f65
* f66 = w_2015; expected 8719319.0
quietly summarize value if role == "w2015"
scalar f66 = r(sum)
display "w_2015 = " %20.6f f66
* f67 = s_2015; expected 6020348.0
quietly summarize value if role == "s2015"
scalar f67 = r(sum)
display "s_2015 = " %20.6f f67
* f68 = ep_2015; expected 2958607.0
quietly summarize value if role == "ep2015"
scalar f68 = r(sum)
display "ep_2015 = " %20.6f f68
* f69 = s_over_w_2015; expected 0.6904608031888729
scalar f69 = f67/f66
display "s_over_w_2015 = " %20.6f f69
* f70 = ep_share_s_2015; expected 49.143454830185895
scalar f70 = f68/f67*100
display "ep_share_s_2015 = " %20.6f f70
* f71 = w_2016; expected 8332123.0
quietly summarize value if role == "w2016"
scalar f71 = r(sum)
display "w_2016 = " %20.6f f71
* f72 = s_2016; expected 6395647.0
quietly summarize value if role == "s2016"
scalar f72 = r(sum)
display "s_2016 = " %20.6f f72
* f73 = ep_2016; expected 3261512.0
quietly summarize value if role == "ep2016"
scalar f73 = r(sum)
display "ep_2016 = " %20.6f f73
* f74 = s_over_w_2016; expected 0.7675891246444634
scalar f74 = f72/f71
display "s_over_w_2016 = " %20.6f f74
* f75 = ep_share_s_2016; expected 50.99581011897624
scalar f75 = f73/f72*100
display "ep_share_s_2016 = " %20.6f f75
* f76 = w_2017; expected 8120313.0
quietly summarize value if role == "w2017"
scalar f76 = r(sum)
display "w_2017 = " %20.6f f76
* f77 = s_2017; expected 6145809.0
quietly summarize value if role == "s2017"
scalar f77 = r(sum)
display "s_2017 = " %20.6f f77
* f78 = ep_2017; expected 2954880.0
quietly summarize value if role == "ep2017"
scalar f78 = r(sum)
display "ep_2017 = " %20.6f f78
* f79 = s_over_w_2017; expected 0.7568438556494066
scalar f79 = f77/f76
display "s_over_w_2017 = " %20.6f f79
* f80 = ep_share_s_2017; expected 48.07959375242543
scalar f80 = f78/f77*100
display "ep_share_s_2017 = " %20.6f f80
* f81 = w_2018; expected 9137669.0
quietly summarize value if role == "w2018"
scalar f81 = r(sum)
display "w_2018 = " %20.6f f81
* f82 = s_2018; expected 6727699.0
quietly summarize value if role == "s2018"
scalar f82 = r(sum)
display "s_2018 = " %20.6f f82
* f83 = ep_2018; expected 3361598.0
quietly summarize value if role == "ep2018"
scalar f83 = r(sum)
display "ep_2018 = " %20.6f f83
* f84 = s_over_w_2018; expected 0.736259871089662
scalar f84 = f82/f81
display "s_over_w_2018 = " %20.6f f84
* f85 = ep_share_s_2018; expected 49.9665338773331
scalar f85 = f83/f82*100
display "ep_share_s_2018 = " %20.6f f85
* f86 = w_2019; expected 9442932.0
quietly summarize value if role == "w2019"
scalar f86 = r(sum)
display "w_2019 = " %20.6f f86
* f87 = s_2019; expected 6947169.0
quietly summarize value if role == "s2019"
scalar f87 = r(sum)
display "s_2019 = " %20.6f f87
* f88 = ep_2019; expected 3523133.0
quietly summarize value if role == "ep2019"
scalar f88 = r(sum)
display "ep_2019 = " %20.6f f88
* f89 = s_over_w_2019; expected 0.7357004159301369
scalar f89 = f87/f86
display "s_over_w_2019 = " %20.6f f89
* f90 = ep_share_s_2019; expected 50.713218578675715
scalar f90 = f88/f87*100
display "ep_share_s_2019 = " %20.6f f90
* f91 = w_2020; expected 9560261.0
quietly summarize value if role == "w2020"
scalar f91 = r(sum)
display "w_2020 = " %20.6f f91
* f92 = s_2020; expected 7006807.0
quietly summarize value if role == "s2020"
scalar f92 = r(sum)
display "s_2020 = " %20.6f f92
* f93 = ep_2020; expected 3662946.0
quietly summarize value if role == "ep2020"
scalar f93 = r(sum)
display "ep_2020 = " %20.6f f93
* f94 = s_over_w_2020; expected 0.7329095931585968
scalar f94 = f92/f91
display "s_over_w_2020 = " %20.6f f94
* f95 = ep_share_s_2020; expected 52.2769643862033
scalar f95 = f93/f92*100
display "ep_share_s_2020 = " %20.6f f95
* f96 = w_2021; expected 9619088.0
quietly summarize value if role == "w2021"
scalar f96 = r(sum)
display "w_2021 = " %20.6f f96
* f97 = s_2021; expected 7095887.0
quietly summarize value if role == "s2021"
scalar f97 = r(sum)
display "s_2021 = " %20.6f f97
* f98 = ep_2021; expected 3587859.0
quietly summarize value if role == "ep2021"
scalar f98 = r(sum)
display "ep_2021 = " %20.6f f98
* f99 = s_over_w_2021; expected 0.7376881259429169
scalar f99 = f97/f96
display "s_over_w_2021 = " %20.6f f99
* f100 = ep_share_s_2021; expected 50.56251600398936
scalar f100 = f98/f97*100
display "ep_share_s_2021 = " %20.6f f100
* f101 = w_2022; expected 9642714.0
quietly summarize value if role == "w2022"
scalar f101 = r(sum)
display "w_2022 = " %20.6f f101
* f102 = s_2022; expected 7473398.0
quietly summarize value if role == "s2022"
scalar f102 = r(sum)
display "s_2022 = " %20.6f f102
* f103 = ep_2022; expected 3929641.0
quietly summarize value if role == "ep2022"
scalar f103 = r(sum)
display "ep_2022 = " %20.6f f103
* f104 = s_over_w_2022; expected 0.7750305567498943
scalar f104 = f102/f101
display "s_over_w_2022 = " %20.6f f104
* f105 = ep_share_s_2022; expected 52.581717178718435
scalar f105 = f103/f102*100
display "ep_share_s_2022 = " %20.6f f105
* f106 = w_2023; expected 9653717.0
quietly summarize value if role == "w2023"
scalar f106 = r(sum)
display "w_2023 = " %20.6f f106
* f107 = s_2023; expected 7721206.0
quietly summarize value if role == "s2023"
scalar f107 = r(sum)
display "s_2023 = " %20.6f f107
* f108 = ep_2023; expected 4123907.0
quietly summarize value if role == "ep2023"
scalar f108 = r(sum)
display "ep_2023 = " %20.6f f108
* f109 = s_over_w_2023; expected 0.799816899542425
scalar f109 = f107/f106
display "s_over_w_2023 = " %20.6f f109
* f110 = ep_share_s_2023; expected 53.410140851053576
scalar f110 = f108/f107*100
display "ep_share_s_2023 = " %20.6f f110
* f111 = w_2024; expected 9879144.0
quietly summarize value if role == "w2024"
scalar f111 = r(sum)
display "w_2024 = " %20.6f f111
* f112 = s_2024; expected 7901239.0
quietly summarize value if role == "s2024"
scalar f112 = r(sum)
display "s_2024 = " %20.6f f112
* f113 = ep_2024; expected 4262580.0
quietly summarize value if role == "ep2024"
scalar f113 = r(sum)
display "ep_2024 = " %20.6f f113
* f114 = s_over_w_2024; expected 0.7997898400914087
scalar f114 = f112/f111
display "s_over_w_2024 = " %20.6f f114
* f115 = ep_share_s_2024; expected 53.94824786340472
scalar f115 = f113/f112*100
display "ep_share_s_2024 = " %20.6f f115
* f116 = w_2025; expected 10515840.0
quietly summarize value if role == "w2025"
scalar f116 = r(sum)
display "w_2025 = " %20.6f f116
* f117 = s_2025; expected 7777220.0
quietly summarize value if role == "s2025"
scalar f117 = r(sum)
display "s_2025 = " %20.6f f117
* f118 = ep_2025; expected 4114639.0
quietly summarize value if role == "ep2025"
scalar f118 = r(sum)
display "ep_2025 = " %20.6f f118
* f119 = s_over_w_2025; expected 0.7395719219767513
scalar f119 = f117/f116
display "s_over_w_2025 = " %20.6f f119
* f120 = ep_share_s_2025; expected 52.906295565767714
scalar f120 = f118/f117*100
display "ep_share_s_2025 = " %20.6f f120
