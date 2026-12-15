* Reprint the figures of question q29 of chain 920 from q29.csv (Stata; not run here).
* Is gasoline cheaper over the whole year than last year?
* The csv's first 5 lines are its provenance comment; its header is line 6.
import delimited using "q29.csv", clear varnames(6) rowrange(7) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mean_1991; expected 1.100521739130435
quietly summarize value if role == "y1991"
scalar f1 = r(mean)
display "mean_1991 = " %20.6f f1
* f2 = mean_1992; expected 1.0872857142857144
quietly summarize value if role == "y1992"
scalar f2 = r(mean)
display "mean_1992 = " %20.6f f2
* f3 = mean_1993; expected 1.0710204081632653
quietly summarize value if role == "y1993"
scalar f3 = r(mean)
display "mean_1993 = " %20.6f f3
* f4 = mean_1994; expected 1.0739387755102041
quietly summarize value if role == "y1994"
scalar f4 = r(mean)
display "mean_1994 = " %20.6f f4
* f5 = mean_1995; expected 1.1131020408163266
quietly summarize value if role == "y1995"
scalar f5 = r(mean)
display "mean_1995 = " %20.6f f5
* f6 = mean_1996; expected 1.1962448979591838
quietly summarize value if role == "y1996"
scalar f6 = r(mean)
display "mean_1996 = " %20.6f f6
* f7 = mean_1997; expected 1.203795918367347
quietly summarize value if role == "y1997"
scalar f7 = r(mean)
display "mean_1997 = " %20.6f f7
* f8 = mean_1998; expected 1.0350204081632652
quietly summarize value if role == "y1998"
scalar f8 = r(mean)
display "mean_1998 = " %20.6f f8
* f9 = mean_1999; expected 1.1274489795918368
quietly summarize value if role == "y1999"
scalar f9 = r(mean)
display "mean_1999 = " %20.6f f9
* f10 = mean_2000; expected 1.487204081632653
quietly summarize value if role == "y2000"
scalar f10 = r(mean)
display "mean_2000 = " %20.6f f10
* f11 = mean_2001; expected 1.4477755102040817
quietly summarize value if role == "y2001"
scalar f11 = r(mean)
display "mean_2001 = " %20.6f f11
* f12 = mean_2002; expected 1.3406041666666668
quietly summarize value if role == "y2002"
scalar f12 = r(mean)
display "mean_2002 = " %20.6f f12
* f13 = mean_2003; expected 1.5663061224489796
quietly summarize value if role == "y2003"
scalar f13 = r(mean)
display "mean_2003 = " %20.6f f13
* f14 = mean_2004; expected 1.8543265306122447
quietly summarize value if role == "y2004"
scalar f14 = r(mean)
display "mean_2004 = " %20.6f f14
* f15 = mean_2005; expected 2.2749183673469386
quietly summarize value if role == "y2005"
scalar f15 = r(mean)
display "mean_2005 = " %20.6f f15
* f16 = mean_2006; expected 2.5878367346938775
quietly summarize value if role == "y2006"
scalar f16 = r(mean)
display "mean_2006 = " %20.6f f16
* f17 = mean_2007; expected 2.7789591836734697
quietly summarize value if role == "y2007"
scalar f17 = r(mean)
display "mean_2007 = " %20.6f f17
* f18 = mean_2008; expected 3.343734693877551
quietly summarize value if role == "y2008"
scalar f18 = r(mean)
display "mean_2008 = " %20.6f f18
* f19 = mean_2009; expected 2.3377142857142856
quietly summarize value if role == "y2009"
scalar f19 = r(mean)
display "mean_2009 = " %20.6f f19
* f20 = mean_2010; expected 2.7680204081632653
quietly summarize value if role == "y2010"
scalar f20 = r(mean)
display "mean_2010 = " %20.6f f20
* f21 = mean_2011; expected 3.537142857142857
quietly summarize value if role == "y2011"
scalar f21 = r(mean)
display "mean_2011 = " %20.6f f21
* f22 = mean_2012; expected 3.645204081632653
quietly summarize value if role == "y2012"
scalar f22 = r(mean)
display "mean_2012 = " %20.6f f22
* f23 = mean_2013; expected 3.5238125
quietly summarize value if role == "y2013"
scalar f23 = r(mean)
display "mean_2013 = " %20.6f f23
* f24 = mean_2014; expected 3.415163265306122
quietly summarize value if role == "y2014"
scalar f24 = r(mean)
display "mean_2014 = " %20.6f f24
* f25 = mean_2015; expected 2.4535102040816326
quietly summarize value if role == "y2015"
scalar f25 = r(mean)
display "mean_2015 = " %20.6f f25
* f26 = mean_2016; expected 2.1355102040816325
quietly summarize value if role == "y2016"
scalar f26 = r(mean)
display "mean_2016 = " %20.6f f26
* f27 = mean_2017; expected 2.4112857142857145
quietly summarize value if role == "y2017"
scalar f27 = r(mean)
display "mean_2017 = " %20.6f f27
* f28 = mean_2018; expected 2.7491020408163265
quietly summarize value if role == "y2018"
scalar f28 = r(mean)
display "mean_2018 = " %20.6f f28
* f29 = mean_2019; expected 2.6083958333333332
quietly summarize value if role == "y2019"
scalar f29 = r(mean)
display "mean_2019 = " %20.6f f29
* f30 = mean_2020; expected 2.165020408163265
quietly summarize value if role == "y2020"
scalar f30 = r(mean)
display "mean_2020 = " %20.6f f30
* f31 = mean_2021; expected 2.990142857142857
quietly summarize value if role == "y2021"
scalar f31 = r(mean)
display "mean_2021 = " %20.6f f31
* f32 = mean_2022; expected 4.000326530612245
quietly summarize value if role == "y2022"
scalar f32 = r(mean)
display "mean_2022 = " %20.6f f32
* f33 = mean_2023; expected 3.544163265306122
quietly summarize value if role == "y2023"
scalar f33 = r(mean)
display "mean_2023 = " %20.6f f33
* f34 = mean_2024; expected 3.3275510204081633
quietly summarize value if role == "y2024"
scalar f34 = r(mean)
display "mean_2024 = " %20.6f f34
* f35 = mean_2025; expected 3.1126938775510204
quietly summarize value if role == "y2025"
scalar f35 = r(mean)
display "mean_2025 = " %20.6f f35
* f36 = mean_2026; expected 3.854428571428571
quietly summarize value if role == "y2026"
scalar f36 = r(mean)
display "mean_2026 = " %20.6f f36
* f37 = 2026_minus_2025; expected 0.7417346938775506
scalar f37 = f36-f35
display "2026_minus_2025 = " %20.6f f37
* f38 = 2026_vs_2025_pct; expected 23.82934920863875
scalar f38 = (f36/f35-1)*100
display "2026_vs_2025_pct = " %20.6f f38
