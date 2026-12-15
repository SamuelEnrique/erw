* Reprint the figures of question q133 of chain 920 from q133.csv (Stata; not run here).
* Did the country's dams make less electricity than usual this year?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q133.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = h2001; expected 166967299.0
quietly summarize value if role == "h2001"
scalar f1 = r(sum)
display "h2001 = " %20.6f f1
* f2 = h2002; expected 205758928.0
quietly summarize value if role == "h2002"
scalar f2 = r(sum)
display "h2002 = " %20.6f f2
* f3 = h2003; expected 213618310.0
quietly summarize value if role == "h2003"
scalar f3 = r(sum)
display "h2003 = " %20.6f f3
* f4 = h2004; expected 202406750.1
quietly summarize value if role == "h2004"
scalar f4 = r(sum)
display "h2004 = " %20.6f f4
* f5 = h2005; expected 210821070.15
quietly summarize value if role == "h2005"
scalar f5 = r(sum)
display "h2005 = " %20.6f f5
* f6 = h2006; expected 230323564.89
quietly summarize value if role == "h2006"
scalar f6 = r(sum)
display "h2006 = " %20.6f f6
* f7 = h2007; expected 198689813.04
quietly summarize value if role == "h2007"
scalar f7 = r(sum)
display "h2007 = " %20.6f f7
* f8 = h2008; expected 202832018.02
quietly summarize value if role == "h2008"
scalar f8 = r(sum)
display "h2008 = " %20.6f f8
* f9 = h2009; expected 208016516.69
quietly summarize value if role == "h2009"
scalar f9 = r(sum)
display "h2009 = " %20.6f f9
* f10 = h2010; expected 199789471.56
quietly summarize value if role == "h2010"
scalar f10 = r(sum)
display "h2010 = " %20.6f f10
* f11 = h2011; expected 255155042.7
quietly summarize value if role == "h2011"
scalar f11 = r(sum)
display "h2011 = " %20.6f f11
* f12 = h2012; expected 218020851.24
quietly summarize value if role == "h2012"
scalar f12 = r(sum)
display "h2012 = " %20.6f f12
* f13 = h2013; expected 212561655.57
quietly summarize value if role == "h2013"
scalar f13 = r(sum)
display "h2013 = " %20.6f f13
* f14 = h2014; expected 201253698.04
quietly summarize value if role == "h2014"
scalar f14 = r(sum)
display "h2014 = " %20.6f f14
* f15 = h2015; expected 189946290.45000002
quietly summarize value if role == "h2015"
scalar f15 = r(sum)
display "h2015 = " %20.6f f15
* f16 = h2016; expected 209137266.71
quietly summarize value if role == "h2016"
scalar f16 = r(sum)
display "h2016 = " %20.6f f16
* f17 = h2017; expected 240498574.55
quietly summarize value if role == "h2017"
scalar f17 = r(sum)
display "h2017 = " %20.6f f17
* f18 = h2018; expected 228265920.17
quietly summarize value if role == "h2018"
scalar f18 = r(sum)
display "h2018 = " %20.6f f18
* f19 = h2019; expected 227872138.91
quietly summarize value if role == "h2019"
scalar f19 = r(sum)
display "h2019 = " %20.6f f19
* f20 = h2020; expected 224062982.38
quietly summarize value if role == "h2020"
scalar f20 = r(sum)
display "h2020 = " %20.6f f20
* f21 = h2021; expected 191516780.9
quietly summarize value if role == "h2021"
scalar f21 = r(sum)
display "h2021 = " %20.6f f21
* f22 = h2022; expected 202093560.13
quietly summarize value if role == "h2022"
scalar f22 = r(sum)
display "h2022 = " %20.6f f22
* f23 = h2023; expected 193276446.95
quietly summarize value if role == "h2023"
scalar f23 = r(sum)
display "h2023 = " %20.6f f23
* f24 = h2024; expected 191287279.26
quietly summarize value if role == "h2024"
scalar f24 = r(sum)
display "h2024 = " %20.6f f24
* f25 = h2025; expected 188615185.4
quietly summarize value if role == "h2025"
scalar f25 = r(sum)
display "h2025 = " %20.6f f25
* f26 = h2026; expected 196414790.6
quietly summarize value if role == "h2026"
scalar f26 = r(sum)
display "h2026 = " %20.6f f26
* f27 = ten_sum; expected 2096626135.36
quietly summarize value if role == "ten"
scalar f27 = r(sum)
display "ten_sum = " %20.6f f27
* f28 = ten_avg; expected 209662613.536
scalar f28 = f27*0.1
display "ten_avg = " %20.6f f28
* f29 = h26_vs_avg; expected -6.31863865119916
scalar f29 = (f26/f28-1)*100
display "h26_vs_avg = " %20.6f f29
* f30 = h26_vs_25; expected 4.135194726479319
scalar f30 = (f26/f25-1)*100
display "h26_vs_25 = " %20.6f f30
