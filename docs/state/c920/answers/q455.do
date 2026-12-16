* Reprint the figures of question q455 of chain 920 from q455.csv (Stata; not run here).
* How fast do the utilities themselves expect their busiest hour to grow over the next ten years, in their newest filings against five years earlier?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q455.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = areas_2007; expected 147.0
quietly summarize value if role == "r2007"
scalar f1 = r(N)
display "areas_2007 = " %20.6f f1
* f2 = areas_2008; expected 148.0
quietly summarize value if role == "r2008"
scalar f2 = r(N)
display "areas_2008 = " %20.6f f2
* f3 = areas_2009; expected 124.0
quietly summarize value if role == "r2009"
scalar f3 = r(N)
display "areas_2009 = " %20.6f f3
* f4 = areas_2010; expected 123.0
quietly summarize value if role == "r2010"
scalar f4 = r(N)
display "areas_2010 = " %20.6f f4
* f5 = areas_2011; expected 119.0
quietly summarize value if role == "r2011"
scalar f5 = r(N)
display "areas_2011 = " %20.6f f5
* f6 = areas_2012; expected 119.0
quietly summarize value if role == "r2012"
scalar f6 = r(N)
display "areas_2012 = " %20.6f f6
* f7 = areas_2013; expected 117.0
quietly summarize value if role == "r2013"
scalar f7 = r(N)
display "areas_2013 = " %20.6f f7
* f8 = areas_2014; expected 98.0
quietly summarize value if role == "r2014"
scalar f8 = r(N)
display "areas_2014 = " %20.6f f8
* f9 = areas_2015; expected 98.0
quietly summarize value if role == "r2015"
scalar f9 = r(N)
display "areas_2015 = " %20.6f f9
* f10 = areas_2016; expected 97.0
quietly summarize value if role == "r2016"
scalar f10 = r(N)
display "areas_2016 = " %20.6f f10
* f11 = areas_2017; expected 95.0
quietly summarize value if role == "r2017"
scalar f11 = r(N)
display "areas_2017 = " %20.6f f11
* f12 = areas_2018; expected 95.0
quietly summarize value if role == "r2018"
scalar f12 = r(N)
display "areas_2018 = " %20.6f f12
* f13 = areas_2019; expected 93.0
quietly summarize value if role == "r2019"
scalar f13 = r(N)
display "areas_2019 = " %20.6f f13
* f14 = areas_2020; expected 93.0
quietly summarize value if role == "r2020"
scalar f14 = r(N)
display "areas_2020 = " %20.6f f14
* f15 = areas_2021; expected 86.0
quietly summarize value if role == "r2021"
scalar f15 = r(N)
display "areas_2021 = " %20.6f f15
* f16 = areas_2022; expected 89.0
quietly summarize value if role == "r2022"
scalar f16 = r(N)
display "areas_2022 = " %20.6f f16
* f17 = areas_2023; expected 88.0
quietly summarize value if role == "r2023"
scalar f17 = r(N)
display "areas_2023 = " %20.6f f17
* f18 = areas_2024; expected 88.0
quietly summarize value if role == "r2024"
scalar f18 = r(N)
display "areas_2024 = " %20.6f f18
* f19 = areas_2025; expected 87.0
quietly summarize value if role == "r2025"
scalar f19 = r(N)
display "areas_2025 = " %20.6f f19
