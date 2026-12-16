* Reprint the figures of question q431 of chain 920 from q431.csv (Stata; not run here).
* How long does a new power plant wait from asking to connect to the grid to switching on, and is the wait getting longer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q431.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = median_months_2000; expected 8.25
quietly summarize value if role == "median_months2000"
assert r(N) == 1
scalar f1 = r(mean)
display "median_months_2000 = " %20.6f f1
* f2 = projects_2000; expected 12.0
quietly summarize value if role == "projects2000"
assert r(N) == 1
scalar f2 = r(mean)
display "projects_2000 = " %20.6f f2
* f3 = median_months_2001; expected 15.0
quietly summarize value if role == "median_months2001"
assert r(N) == 1
scalar f3 = r(mean)
display "median_months_2001 = " %20.6f f3
* f4 = projects_2001; expected 25.0
quietly summarize value if role == "projects2001"
assert r(N) == 1
scalar f4 = r(mean)
display "projects_2001 = " %20.6f f4
* f5 = median_months_2002; expected 27.1
quietly summarize value if role == "median_months2002"
assert r(N) == 1
scalar f5 = r(mean)
display "median_months_2002 = " %20.6f f5
* f6 = projects_2002; expected 38.0
quietly summarize value if role == "projects2002"
assert r(N) == 1
scalar f6 = r(mean)
display "projects_2002 = " %20.6f f6
* f7 = median_months_2003; expected 24.0
quietly summarize value if role == "median_months2003"
assert r(N) == 1
scalar f7 = r(mean)
display "median_months_2003 = " %20.6f f7
* f8 = projects_2003; expected 51.0
quietly summarize value if role == "projects2003"
assert r(N) == 1
scalar f8 = r(mean)
display "projects_2003 = " %20.6f f8
* f9 = median_months_2004; expected 28.3
quietly summarize value if role == "median_months2004"
assert r(N) == 1
scalar f9 = r(mean)
display "median_months_2004 = " %20.6f f9
* f10 = projects_2004; expected 49.0
quietly summarize value if role == "projects2004"
assert r(N) == 1
scalar f10 = r(mean)
display "projects_2004 = " %20.6f f10
* f11 = median_months_2005; expected 17.65
quietly summarize value if role == "median_months2005"
assert r(N) == 1
scalar f11 = r(mean)
display "median_months_2005 = " %20.6f f11
* f12 = projects_2005; expected 64.0
quietly summarize value if role == "projects2005"
assert r(N) == 1
scalar f12 = r(mean)
display "projects_2005 = " %20.6f f12
* f13 = median_months_2006; expected 22.5
quietly summarize value if role == "median_months2006"
assert r(N) == 1
scalar f13 = r(mean)
display "median_months_2006 = " %20.6f f13
* f14 = projects_2006; expected 77.0
quietly summarize value if role == "projects2006"
assert r(N) == 1
scalar f14 = r(mean)
display "projects_2006 = " %20.6f f14
* f15 = median_months_2007; expected 24.85
quietly summarize value if role == "median_months2007"
assert r(N) == 1
scalar f15 = r(mean)
display "median_months_2007 = " %20.6f f15
* f16 = projects_2007; expected 98.0
quietly summarize value if role == "projects2007"
assert r(N) == 1
scalar f16 = r(mean)
display "projects_2007 = " %20.6f f16
* f17 = median_months_2008; expected 21.5
quietly summarize value if role == "median_months2008"
assert r(N) == 1
scalar f17 = r(mean)
display "median_months_2008 = " %20.6f f17
* f18 = projects_2008; expected 117.0
quietly summarize value if role == "projects2008"
assert r(N) == 1
scalar f18 = r(mean)
display "projects_2008 = " %20.6f f18
* f19 = median_months_2009; expected 30.75
quietly summarize value if role == "median_months2009"
assert r(N) == 1
scalar f19 = r(mean)
display "median_months_2009 = " %20.6f f19
* f20 = projects_2009; expected 96.0
quietly summarize value if role == "projects2009"
assert r(N) == 1
scalar f20 = r(mean)
display "projects_2009 = " %20.6f f20
* f21 = median_months_2010; expected 33.4
quietly summarize value if role == "median_months2010"
assert r(N) == 1
scalar f21 = r(mean)
display "median_months_2010 = " %20.6f f21
* f22 = projects_2010; expected 107.0
quietly summarize value if role == "projects2010"
assert r(N) == 1
scalar f22 = r(mean)
display "projects_2010 = " %20.6f f22
* f23 = median_months_2011; expected 34.5
quietly summarize value if role == "median_months2011"
assert r(N) == 1
scalar f23 = r(mean)
display "median_months_2011 = " %20.6f f23
* f24 = projects_2011; expected 121.0
quietly summarize value if role == "projects2011"
assert r(N) == 1
scalar f24 = r(mean)
display "projects_2011 = " %20.6f f24
* f25 = median_months_2012; expected 31.25
quietly summarize value if role == "median_months2012"
assert r(N) == 1
scalar f25 = r(mean)
display "median_months_2012 = " %20.6f f25
* f26 = projects_2012; expected 138.0
quietly summarize value if role == "projects2012"
assert r(N) == 1
scalar f26 = r(mean)
display "projects_2012 = " %20.6f f26
* f27 = median_months_2013; expected 32.8
quietly summarize value if role == "median_months2013"
assert r(N) == 1
scalar f27 = r(mean)
display "median_months_2013 = " %20.6f f27
* f28 = projects_2013; expected 99.0
quietly summarize value if role == "projects2013"
assert r(N) == 1
scalar f28 = r(mean)
display "projects_2013 = " %20.6f f28
* f29 = median_months_2014; expected 47.1
quietly summarize value if role == "median_months2014"
assert r(N) == 1
scalar f29 = r(mean)
display "median_months_2014 = " %20.6f f29
* f30 = projects_2014; expected 105.0
quietly summarize value if role == "projects2014"
assert r(N) == 1
scalar f30 = r(mean)
display "projects_2014 = " %20.6f f30
* f31 = median_months_2015; expected 37.85
quietly summarize value if role == "median_months2015"
assert r(N) == 1
scalar f31 = r(mean)
display "median_months_2015 = " %20.6f f31
* f32 = projects_2015; expected 158.0
quietly summarize value if role == "projects2015"
assert r(N) == 1
scalar f32 = r(mean)
display "projects_2015 = " %20.6f f32
* f33 = median_months_2016; expected 42.0
quietly summarize value if role == "median_months2016"
assert r(N) == 1
scalar f33 = r(mean)
display "median_months_2016 = " %20.6f f33
* f34 = projects_2016; expected 171.0
quietly summarize value if role == "projects2016"
assert r(N) == 1
scalar f34 = r(mean)
display "projects_2016 = " %20.6f f34
* f35 = median_months_2017; expected 39.45
quietly summarize value if role == "median_months2017"
assert r(N) == 1
scalar f35 = r(mean)
display "median_months_2017 = " %20.6f f35
* f36 = projects_2017; expected 132.0
quietly summarize value if role == "projects2017"
assert r(N) == 1
scalar f36 = r(mean)
display "projects_2017 = " %20.6f f36
* f37 = median_months_2018; expected 42.95
quietly summarize value if role == "median_months2018"
assert r(N) == 1
scalar f37 = r(mean)
display "median_months_2018 = " %20.6f f37
* f38 = projects_2018; expected 142.0
quietly summarize value if role == "projects2018"
assert r(N) == 1
scalar f38 = r(mean)
display "projects_2018 = " %20.6f f38
* f39 = median_months_2019; expected 46.3
quietly summarize value if role == "median_months2019"
assert r(N) == 1
scalar f39 = r(mean)
display "median_months_2019 = " %20.6f f39
* f40 = projects_2019; expected 145.0
quietly summarize value if role == "projects2019"
assert r(N) == 1
scalar f40 = r(mean)
display "projects_2019 = " %20.6f f40
* f41 = median_months_2020; expected 44.85
quietly summarize value if role == "median_months2020"
assert r(N) == 1
scalar f41 = r(mean)
display "median_months_2020 = " %20.6f f41
* f42 = projects_2020; expected 188.0
quietly summarize value if role == "projects2020"
assert r(N) == 1
scalar f42 = r(mean)
display "projects_2020 = " %20.6f f42
* f43 = median_months_2021; expected 50.0
quietly summarize value if role == "median_months2021"
assert r(N) == 1
scalar f43 = r(mean)
display "median_months_2021 = " %20.6f f43
* f44 = projects_2021; expected 183.0
quietly summarize value if role == "projects2021"
assert r(N) == 1
scalar f44 = r(mean)
display "projects_2021 = " %20.6f f44
* f45 = median_months_2022; expected 57.95
quietly summarize value if role == "median_months2022"
assert r(N) == 1
scalar f45 = r(mean)
display "median_months_2022 = " %20.6f f45
* f46 = projects_2022; expected 156.0
quietly summarize value if role == "projects2022"
assert r(N) == 1
scalar f46 = r(mean)
display "projects_2022 = " %20.6f f46
* f47 = median_months_2023; expected 56.2
quietly summarize value if role == "median_months2023"
assert r(N) == 1
scalar f47 = r(mean)
display "median_months_2023 = " %20.6f f47
* f48 = projects_2023; expected 205.0
quietly summarize value if role == "projects2023"
assert r(N) == 1
scalar f48 = r(mean)
display "projects_2023 = " %20.6f f48
* f49 = median_months_2024; expected 61.4
quietly summarize value if role == "median_months2024"
assert r(N) == 1
scalar f49 = r(mean)
display "median_months_2024 = " %20.6f f49
* f50 = projects_2024; expected 257.0
quietly summarize value if role == "projects2024"
assert r(N) == 1
scalar f50 = r(mean)
display "projects_2024 = " %20.6f f50
* f51 = median_months_2025; expected 65.3
quietly summarize value if role == "median_months2025"
assert r(N) == 1
scalar f51 = r(mean)
display "median_months_2025 = " %20.6f f51
* f52 = projects_2025; expected 163.0
quietly summarize value if role == "projects2025"
assert r(N) == 1
scalar f52 = r(mean)
display "projects_2025 = " %20.6f f52
* f53 = median_5y_2025; expected 56.8
quietly summarize value if role == "median_months_5y2025"
assert r(N) == 1
scalar f53 = r(mean)
display "median_5y_2025 = " %20.6f f53
* f54 = median_5y_2015; expected 36.3
quietly summarize value if role == "median_months_5y2015"
assert r(N) == 1
scalar f54 = r(mean)
display "median_5y_2015 = " %20.6f f54
* f55 = median_max; expected 65.3
quietly summarize value if role == "medall"
scalar f55 = r(max)
display "median_max = " %20.6f f55
* f56 = median_max_year; expected 2025
quietly summarize value if role == "medall"
levelsof label if role == "medall" & value == r(max), local(f56) clean
display "median_max_year = `f56'"
* f57 = years_2025; expected 5.441666666666666
scalar f57 = f51*0.08333333333333333
display "years_2025 = " %20.6f f57
* f58 = years_2008; expected 1.7916666666666665
scalar f58 = f17*0.08333333333333333
display "years_2008 = " %20.6f f58
* f59 = years_2015; expected 3.154166666666667
scalar f59 = f31*0.08333333333333333
display "years_2015 = " %20.6f f59
