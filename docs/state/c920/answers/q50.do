* Reprint the figures of question q50 of chain 920 from q50.csv (Stata; not run here).
* Did diesel get dearer or cheaper this year, and did it move as gasoline did?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q50.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dsl_1995; expected 1.1077755102040816
quietly summarize value if role == "dsl_1995"
scalar f1 = r(mean)
display "dsl_1995 = " %20.6f f1
* f2 = dsl_1996; expected 1.2295510204081632
quietly summarize value if role == "dsl_1996"
scalar f2 = r(mean)
display "dsl_1996 = " %20.6f f2
* f3 = dsl_1997; expected 1.2009183673469388
quietly summarize value if role == "dsl_1997"
scalar f3 = r(mean)
display "dsl_1997 = " %20.6f f3
* f4 = dsl_1998; expected 1.0484897959183672
quietly summarize value if role == "dsl_1998"
scalar f4 = r(mean)
display "dsl_1998 = " %20.6f f4
* f5 = dsl_1999; expected 1.1100816326530611
quietly summarize value if role == "dsl_1999"
scalar f5 = r(mean)
display "dsl_1999 = " %20.6f f5
* f6 = dsl_2000; expected 1.487408163265306
quietly summarize value if role == "dsl_2000"
scalar f6 = r(mean)
display "dsl_2000 = " %20.6f f6
* f7 = dsl_2001; expected 1.4201632653061222
quietly summarize value if role == "dsl_2001"
scalar f7 = r(mean)
display "dsl_2001 = " %20.6f f7
* f8 = dsl_2002; expected 1.3110816326530612
quietly summarize value if role == "dsl_2002"
scalar f8 = r(mean)
display "dsl_2002 = " %20.6f f8
* f9 = dsl_2003; expected 1.5100612244897957
quietly summarize value if role == "dsl_2003"
scalar f9 = r(mean)
display "dsl_2003 = " %20.6f f9
* f10 = dsl_2004; expected 1.7989591836734693
quietly summarize value if role == "dsl_2004"
scalar f10 = r(mean)
display "dsl_2004 = " %20.6f f10
* f11 = dsl_2005; expected 2.3986326530612243
quietly summarize value if role == "dsl_2005"
scalar f11 = r(mean)
display "dsl_2005 = " %20.6f f11
* f12 = dsl_2006; expected 2.710795918367347
quietly summarize value if role == "dsl_2006"
scalar f12 = r(mean)
display "dsl_2006 = " %20.6f f12
* f13 = dsl_2007; expected 2.8496122448979593
quietly summarize value if role == "dsl_2007"
scalar f13 = r(mean)
display "dsl_2007 = " %20.6f f13
* f14 = dsl_2008; expected 3.890591836734694
quietly summarize value if role == "dsl_2008"
scalar f14 = r(mean)
display "dsl_2008 = " %20.6f f14
* f15 = dsl_2009; expected 2.450918367346939
quietly summarize value if role == "dsl_2009"
scalar f15 = r(mean)
display "dsl_2009 = " %20.6f f15
* f16 = dsl_2010; expected 2.975265306122449
quietly summarize value if role == "dsl_2010"
scalar f16 = r(mean)
display "dsl_2010 = " %20.6f f16
* f17 = dsl_2011; expected 3.8398367346938773
quietly summarize value if role == "dsl_2011"
scalar f17 = r(mean)
display "dsl_2011 = " %20.6f f17
* f18 = dsl_2012; expected 3.96965306122449
quietly summarize value if role == "dsl_2012"
scalar f18 = r(mean)
display "dsl_2012 = " %20.6f f18
* f19 = dsl_2013; expected 3.924142857142857
quietly summarize value if role == "dsl_2013"
scalar f19 = r(mean)
display "dsl_2013 = " %20.6f f19
* f20 = dsl_2014; expected 3.856489795918367
quietly summarize value if role == "dsl_2014"
scalar f20 = r(mean)
display "dsl_2014 = " %20.6f f20
* f21 = dsl_2015; expected 2.7323673469387755
quietly summarize value if role == "dsl_2015"
scalar f21 = r(mean)
display "dsl_2015 = " %20.6f f21
* f22 = dsl_2016; expected 2.290714285714286
quietly summarize value if role == "dsl_2016"
scalar f22 = r(mean)
display "dsl_2016 = " %20.6f f22
* f23 = dsl_2017; expected 2.6344489795918364
quietly summarize value if role == "dsl_2017"
scalar f23 = r(mean)
display "dsl_2017 = " %20.6f f23
* f24 = dsl_2018; expected 3.1838367346938776
quietly summarize value if role == "dsl_2018"
scalar f24 = r(mean)
display "dsl_2018 = " %20.6f f24
* f25 = dsl_2019; expected 3.056061224489796
quietly summarize value if role == "dsl_2019"
scalar f25 = r(mean)
display "dsl_2019 = " %20.6f f25
* f26 = dsl_2020; expected 2.547530612244898
quietly summarize value if role == "dsl_2020"
scalar f26 = r(mean)
display "dsl_2020 = " %20.6f f26
* f27 = dsl_2021; expected 3.2657346938775507
quietly summarize value if role == "dsl_2021"
scalar f27 = r(mean)
display "dsl_2021 = " %20.6f f27
* f28 = dsl_2022; expected 5.010979591836735
quietly summarize value if role == "dsl_2022"
scalar f28 = r(mean)
display "dsl_2022 = " %20.6f f28
* f29 = dsl_2023; expected 4.231408163265306
quietly summarize value if role == "dsl_2023"
scalar f29 = r(mean)
display "dsl_2023 = " %20.6f f29
* f30 = dsl_2024; expected 3.7822244897959187
quietly summarize value if role == "dsl_2024"
scalar f30 = r(mean)
display "dsl_2024 = " %20.6f f30
* f31 = dsl_2025; expected 3.6668367346938777
quietly summarize value if role == "dsl_2025"
scalar f31 = r(mean)
display "dsl_2025 = " %20.6f f31
* f32 = dsl_2026; expected 5.208469387755102
quietly summarize value if role == "dsl_2026"
scalar f32 = r(mean)
display "dsl_2026 = " %20.6f f32
* f33 = gas_2026; expected 3.854428571428571
quietly summarize value if role == "gas_2026"
scalar f33 = r(mean)
display "gas_2026 = " %20.6f f33
* f34 = gas_2025; expected 3.1126938775510204
quietly summarize value if role == "gas_2025"
scalar f34 = r(mean)
display "gas_2025 = " %20.6f f34
* f35 = dsl_pct; expected 42.04257687491302
scalar f35 = (f32/f31-1)*100
display "dsl_pct = " %20.6f f35
* f36 = gas_pct; expected 23.82934920863875
scalar f36 = (f33/f34-1)*100
display "gas_pct = " %20.6f f36
