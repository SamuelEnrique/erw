* Reprint the figures of question q684 of chain 920 from q684.csv (Stata; not run here).
* Does Canada sell the US more electricity in winter or in summer, and by how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q684.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = exp_winter_months; expected 30.0
quietly summarize value if role == "exp_w"
scalar f1 = r(N)
display "exp_winter_months = " %20.6f f1
* f2 = exp_summer_months; expected 30.0
quietly summarize value if role == "exp_s"
scalar f2 = r(N)
display "exp_summer_months = " %20.6f f2
* f3 = exp_winter_mean; expected 4837012.333333333
quietly summarize value if role == "exp_w"
scalar f3 = r(mean)
display "exp_winter_mean = " %20.6f f3
* f4 = exp_summer_mean; expected 5676543.8
quietly summarize value if role == "exp_s"
scalar f4 = r(mean)
display "exp_summer_mean = " %20.6f f4
* f5 = exp_winter_over_summer; expected 0.8521051723996798
scalar f5 = f3/f4
display "exp_winter_over_summer = " %20.6f f5
* f6 = exp_winter2526; expected 9066882.0
quietly summarize value if role == "exp_w26"
scalar f6 = r(sum)
display "exp_winter2526 = " %20.6f f6
* f7 = exp_summer2025; expected 8631030.0
quietly summarize value if role == "exp_s25"
scalar f7 = r(sum)
display "exp_summer2025 = " %20.6f f7
* f8 = imp_winter_months; expected 30.0
quietly summarize value if role == "imp_w"
scalar f8 = r(N)
display "imp_winter_months = " %20.6f f8
* f9 = imp_summer_months; expected 30.0
quietly summarize value if role == "imp_s"
scalar f9 = r(N)
display "imp_summer_months = " %20.6f f9
* f10 = imp_winter_mean; expected 1341752.8666666667
quietly summarize value if role == "imp_w"
scalar f10 = r(mean)
display "imp_winter_mean = " %20.6f f10
* f11 = imp_summer_mean; expected 1150260.9333333333
quietly summarize value if role == "imp_s"
scalar f11 = r(mean)
display "imp_summer_mean = " %20.6f f11
* f12 = imp_winter_over_summer; expected 1.1664769512587114
scalar f12 = f10/f11
display "imp_winter_over_summer = " %20.6f f12
* f13 = imp_winter2526; expected 7655058.0
quietly summarize value if role == "imp_w26"
scalar f13 = r(sum)
display "imp_winter2526 = " %20.6f f13
* f14 = imp_summer2025; expected 6113531.0
quietly summarize value if role == "imp_s25"
scalar f14 = r(sum)
display "imp_summer2025 = " %20.6f f14
* f15 = exp_w2009; expected 10817152.0
quietly summarize value if role == "exp_w2009"
scalar f15 = r(sum)
display "exp_w2009 = " %20.6f f15
* f16 = imp_w2009; expected 5109611.0
quietly summarize value if role == "imp_w2009"
scalar f16 = r(sum)
display "imp_w2009 = " %20.6f f16
* f17 = net_w2009; expected 5707541.0
scalar f17 = f15-f16
display "net_w2009 = " %20.6f f17
* f18 = exp_w2010; expected 14183856.0
quietly summarize value if role == "exp_w2010"
scalar f18 = r(sum)
display "exp_w2010 = " %20.6f f18
* f19 = imp_w2010; expected 3440828.0
quietly summarize value if role == "imp_w2010"
scalar f19 = r(sum)
display "imp_w2010 = " %20.6f f19
* f20 = net_w2010; expected 10743028.0
scalar f20 = f18-f19
display "net_w2010 = " %20.6f f20
* f21 = exp_w2011; expected 11786833.0
quietly summarize value if role == "exp_w2011"
scalar f21 = r(sum)
display "exp_w2011 = " %20.6f f21
* f22 = imp_w2011; expected 4222918.0
quietly summarize value if role == "imp_w2011"
scalar f22 = r(sum)
display "imp_w2011 = " %20.6f f22
* f23 = net_w2011; expected 7563915.0
scalar f23 = f21-f22
display "net_w2011 = " %20.6f f23
* f24 = exp_w2012; expected 11672246.0
quietly summarize value if role == "exp_w2012"
scalar f24 = r(sum)
display "exp_w2012 = " %20.6f f24
* f25 = imp_w2012; expected 2580482.0
quietly summarize value if role == "imp_w2012"
scalar f25 = r(sum)
display "imp_w2012 = " %20.6f f25
* f26 = net_w2012; expected 9091764.0
scalar f26 = f24-f25
display "net_w2012 = " %20.6f f26
* f27 = exp_w2013; expected 13572790.0
quietly summarize value if role == "exp_w2013"
scalar f27 = r(sum)
display "exp_w2013 = " %20.6f f27
* f28 = imp_w2013; expected 2808649.0
quietly summarize value if role == "imp_w2013"
scalar f28 = r(sum)
display "imp_w2013 = " %20.6f f28
* f29 = net_w2013; expected 10764141.0
scalar f29 = f27-f28
display "net_w2013 = " %20.6f f29
* f30 = exp_w2014; expected 13446817.0
quietly summarize value if role == "exp_w2014"
scalar f30 = r(sum)
display "exp_w2014 = " %20.6f f30
* f31 = imp_w2014; expected 3558595.0
quietly summarize value if role == "imp_w2014"
scalar f31 = r(sum)
display "imp_w2014 = " %20.6f f31
* f32 = net_w2014; expected 9888222.0
scalar f32 = f30-f31
display "net_w2014 = " %20.6f f32
* f33 = exp_w2015; expected 15733289.0
quietly summarize value if role == "exp_w2015"
scalar f33 = r(sum)
display "exp_w2015 = " %20.6f f33
* f34 = imp_w2015; expected 2888536.0
quietly summarize value if role == "imp_w2015"
scalar f34 = r(sum)
display "imp_w2015 = " %20.6f f34
* f35 = net_w2015; expected 12844753.0
scalar f35 = f33-f34
display "net_w2015 = " %20.6f f35
* f36 = exp_w2016; expected 16889703.0
quietly summarize value if role == "exp_w2016"
scalar f36 = r(sum)
display "exp_w2016 = " %20.6f f36
* f37 = imp_w2016; expected 2317675.0
quietly summarize value if role == "imp_w2016"
scalar f37 = r(sum)
display "imp_w2016 = " %20.6f f37
* f38 = net_w2016; expected 14572028.0
scalar f38 = f36-f37
display "net_w2016 = " %20.6f f38
* f39 = exp_w2017; expected 18537865.0
quietly summarize value if role == "exp_w2017"
scalar f39 = r(sum)
display "exp_w2017 = " %20.6f f39
* f40 = imp_w2017; expected 2065916.0
quietly summarize value if role == "imp_w2017"
scalar f40 = r(sum)
display "imp_w2017 = " %20.6f f40
* f41 = net_w2017; expected 16471949.0
scalar f41 = f39-f40
display "net_w2017 = " %20.6f f41
* f42 = exp_w2018; expected 15439111.0
quietly summarize value if role == "exp_w2018"
scalar f42 = r(sum)
display "exp_w2018 = " %20.6f f42
* f43 = imp_w2018; expected 3562053.0
quietly summarize value if role == "imp_w2018"
scalar f43 = r(sum)
display "imp_w2018 = " %20.6f f43
* f44 = net_w2018; expected 11877058.0
scalar f44 = f42-f43
display "net_w2018 = " %20.6f f44
* f45 = exp_w2019; expected 14579032.0
quietly summarize value if role == "exp_w2019"
scalar f45 = r(sum)
display "exp_w2019 = " %20.6f f45
* f46 = imp_w2019; expected 3123580.0
quietly summarize value if role == "imp_w2019"
scalar f46 = r(sum)
display "imp_w2019 = " %20.6f f46
* f47 = net_w2019; expected 11455452.0
scalar f47 = f45-f46
display "net_w2019 = " %20.6f f47
* f48 = exp_w2020; expected 15414217.0
quietly summarize value if role == "exp_w2020"
scalar f48 = r(sum)
display "exp_w2020 = " %20.6f f48
* f49 = imp_w2020; expected 2855317.0
quietly summarize value if role == "imp_w2020"
scalar f49 = r(sum)
display "imp_w2020 = " %20.6f f49
* f50 = net_w2020; expected 12558900.0
scalar f50 = f48-f49
display "net_w2020 = " %20.6f f50
* f51 = exp_w2021; expected 15882388.0
quietly summarize value if role == "exp_w2021"
scalar f51 = r(sum)
display "exp_w2021 = " %20.6f f51
* f52 = imp_w2021; expected 2752984.0
quietly summarize value if role == "imp_w2021"
scalar f52 = r(sum)
display "imp_w2021 = " %20.6f f52
* f53 = net_w2021; expected 13129404.0
scalar f53 = f51-f52
display "net_w2021 = " %20.6f f53
* f54 = exp_w2022; expected 14598879.0
quietly summarize value if role == "exp_w2022"
scalar f54 = r(sum)
display "exp_w2022 = " %20.6f f54
* f55 = imp_w2022; expected 4849897.0
quietly summarize value if role == "imp_w2022"
scalar f55 = r(sum)
display "imp_w2022 = " %20.6f f55
* f56 = net_w2022; expected 9748982.0
scalar f56 = f54-f55
display "net_w2022 = " %20.6f f56
* f57 = exp_w2023; expected 15170482.0
quietly summarize value if role == "exp_w2023"
scalar f57 = r(sum)
display "exp_w2023 = " %20.6f f57
* f58 = imp_w2023; expected 3579063.0
quietly summarize value if role == "imp_w2023"
scalar f58 = r(sum)
display "imp_w2023 = " %20.6f f58
* f59 = net_w2023; expected 11591419.0
scalar f59 = f57-f58
display "net_w2023 = " %20.6f f59
* f60 = exp_w2024; expected 9827853.0
quietly summarize value if role == "exp_w2024"
scalar f60 = r(sum)
display "exp_w2024 = " %20.6f f60
* f61 = imp_w2024; expected 7554310.0
quietly summarize value if role == "imp_w2024"
scalar f61 = r(sum)
display "imp_w2024 = " %20.6f f61
* f62 = net_w2024; expected 2273543.0
scalar f62 = f60-f61
display "net_w2024 = " %20.6f f62
* f63 = exp_w2025; expected 11701311.0
quietly summarize value if role == "exp_w2025"
scalar f63 = r(sum)
display "exp_w2025 = " %20.6f f63
* f64 = imp_w2025; expected 5238634.0
quietly summarize value if role == "imp_w2025"
scalar f64 = r(sum)
display "imp_w2025 = " %20.6f f64
* f65 = net_w2025; expected 6462677.0
scalar f65 = f63-f64
display "net_w2025 = " %20.6f f65
* f66 = exp_w2026; expected 9066882.0
quietly summarize value if role == "exp_w2026"
scalar f66 = r(sum)
display "exp_w2026 = " %20.6f f66
* f67 = imp_w2026; expected 7655058.0
quietly summarize value if role == "imp_w2026"
scalar f67 = r(sum)
display "imp_w2026 = " %20.6f f67
* f68 = net_w2026; expected 1411824.0
scalar f68 = f66-f67
display "net_w2026 = " %20.6f f68
