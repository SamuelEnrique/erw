* Reprint the figures of question q353 of chain 920 from q353.csv (Stata; not run here).
* How many coal mines are still working in the US, against 2008?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q353.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = mines_2010; expected 1287.0
quietly summarize value if role == "m2010"
scalar f1 = r(N)
display "mines_2010 = " %20.6f f1
* f2 = tons_2010; expected 1086385806.0
quietly summarize value if role == "m2010"
scalar f2 = r(sum)
display "tons_2010 = " %20.6f f2
* f3 = mines_2011; expected 1326.0
quietly summarize value if role == "m2011"
scalar f3 = r(N)
display "mines_2011 = " %20.6f f3
* f4 = tons_2011; expected 1094967246.0
quietly summarize value if role == "m2011"
scalar f4 = r(sum)
display "tons_2011 = " %20.6f f4
* f5 = mines_2012; expected 1230.0
quietly summarize value if role == "m2012"
scalar f5 = r(N)
display "mines_2012 = " %20.6f f5
* f6 = tons_2012; expected 1017762844.0
quietly summarize value if role == "m2012"
scalar f6 = r(sum)
display "tons_2012 = " %20.6f f6
* f7 = mines_2013; expected 1064.0
quietly summarize value if role == "m2013"
scalar f7 = r(N)
display "mines_2013 = " %20.6f f7
* f8 = tons_2013; expected 983998063.0
quietly summarize value if role == "m2013"
scalar f8 = r(sum)
display "tons_2013 = " %20.6f f8
* f9 = mines_2014; expected 987.0
quietly summarize value if role == "m2014"
scalar f9 = r(N)
display "mines_2014 = " %20.6f f9
* f10 = tons_2014; expected 1000052461.0
quietly summarize value if role == "m2014"
scalar f10 = r(sum)
display "tons_2014 = " %20.6f f10
* f11 = mines_2015; expected 854.0
quietly summarize value if role == "m2015"
scalar f11 = r(N)
display "mines_2015 = " %20.6f f11
* f12 = tons_2015; expected 896752414.0
quietly summarize value if role == "m2015"
scalar f12 = r(sum)
display "tons_2015 = " %20.6f f12
* f13 = mines_2016; expected 710.0
quietly summarize value if role == "m2016"
scalar f13 = r(N)
display "mines_2016 = " %20.6f f13
* f14 = tons_2016; expected 728318116.0
quietly summarize value if role == "m2016"
scalar f14 = r(sum)
display "tons_2016 = " %20.6f f14
* f15 = mines_2017; expected 685.0
quietly summarize value if role == "m2017"
scalar f15 = r(N)
display "mines_2017 = " %20.6f f15
* f16 = tons_2017; expected 774731380.0
quietly summarize value if role == "m2017"
scalar f16 = r(sum)
display "tons_2017 = " %20.6f f16
* f17 = mines_2018; expected 680.0
quietly summarize value if role == "m2018"
scalar f17 = r(N)
display "mines_2018 = " %20.6f f17
* f18 = tons_2018; expected 756126288.0
quietly summarize value if role == "m2018"
scalar f18 = r(sum)
display "tons_2018 = " %20.6f f18
* f19 = mines_2019; expected 669.0
quietly summarize value if role == "m2019"
scalar f19 = r(N)
display "mines_2019 = " %20.6f f19
* f20 = tons_2019; expected 706289695.0
quietly summarize value if role == "m2019"
scalar f20 = r(sum)
display "tons_2019 = " %20.6f f20
* f21 = mines_2020; expected 552.0
quietly summarize value if role == "m2020"
scalar f21 = r(N)
display "mines_2020 = " %20.6f f21
* f22 = tons_2020; expected 535470872.0
quietly summarize value if role == "m2020"
scalar f22 = r(sum)
display "tons_2020 = " %20.6f f22
* f23 = mines_2021; expected 514.0
quietly summarize value if role == "m2021"
scalar f23 = r(N)
display "mines_2021 = " %20.6f f23
* f24 = tons_2021; expected 577686163.0
quietly summarize value if role == "m2021"
scalar f24 = r(sum)
display "tons_2021 = " %20.6f f24
* f25 = mines_2022; expected 548.0
quietly summarize value if role == "m2022"
scalar f25 = r(N)
display "mines_2022 = " %20.6f f25
* f26 = tons_2022; expected 595379252.0
quietly summarize value if role == "m2022"
scalar f26 = r(sum)
display "tons_2022 = " %20.6f f26
* f27 = mines_2023; expected 561.0
quietly summarize value if role == "m2023"
scalar f27 = r(N)
display "mines_2023 = " %20.6f f27
* f28 = tons_2023; expected 578085383.0
quietly summarize value if role == "m2023"
scalar f28 = r(sum)
display "tons_2023 = " %20.6f f28
* f29 = mines_2024; expected 525.0
quietly summarize value if role == "m2024"
scalar f29 = r(N)
display "mines_2024 = " %20.6f f29
* f30 = tons_2024; expected 512548386.0
quietly summarize value if role == "m2024"
scalar f30 = r(sum)
display "tons_2024 = " %20.6f f30
* f31 = mines_2025; expected 473.0
quietly summarize value if role == "m2025"
scalar f31 = r(N)
display "mines_2025 = " %20.6f f31
* f32 = tons_2025; expected 527653155.0
quietly summarize value if role == "m2025"
scalar f32 = r(sum)
display "tons_2025 = " %20.6f f32
* f33 = mines_vs_2010; expected -63.24786324786324
scalar f33 = (f31/f1-1)*100
display "mines_vs_2010 = " %20.6f f33
* f34 = tons_vs_2010; expected -51.43040786377874
scalar f34 = (f32/f2-1)*100
display "tons_vs_2010 = " %20.6f f34
