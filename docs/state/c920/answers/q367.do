* Reprint the figures of question q367 of chain 920 from q367.csv (Stata; not run here).
* How many safety findings did inspectors give America's nuclear plants this year, against ten years ago?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q367.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = n_2010; expected 970.0
quietly summarize value if role == "y2010"
scalar f1 = r(N)
display "n_2010 = " %20.6f f1
* f2 = above_green_2010; expected 66.0
quietly summarize value if role == "g2010"
scalar f2 = r(N)
display "above_green_2010 = " %20.6f f2
* f3 = n_2011; expected 1075.0
quietly summarize value if role == "y2011"
scalar f3 = r(N)
display "n_2011 = " %20.6f f3
* f4 = above_green_2011; expected 56.0
quietly summarize value if role == "g2011"
scalar f4 = r(N)
display "above_green_2011 = " %20.6f f4
* f5 = n_2012; expected 1007.0
quietly summarize value if role == "y2012"
scalar f5 = r(N)
display "n_2012 = " %20.6f f5
* f6 = above_green_2012; expected 55.0
quietly summarize value if role == "g2012"
scalar f6 = r(N)
display "above_green_2012 = " %20.6f f6
* f7 = n_2013; expected 947.0
quietly summarize value if role == "y2013"
scalar f7 = r(N)
display "n_2013 = " %20.6f f7
* f8 = above_green_2013; expected 53.0
quietly summarize value if role == "g2013"
scalar f8 = r(N)
display "above_green_2013 = " %20.6f f8
* f9 = n_2014; expected 894.0
quietly summarize value if role == "y2014"
scalar f9 = r(N)
display "n_2014 = " %20.6f f9
* f10 = above_green_2014; expected 61.0
quietly summarize value if role == "g2014"
scalar f10 = r(N)
display "above_green_2014 = " %20.6f f10
* f11 = n_2015; expected 862.0
quietly summarize value if role == "y2015"
scalar f11 = r(N)
display "n_2015 = " %20.6f f11
* f12 = above_green_2015; expected 55.0
quietly summarize value if role == "g2015"
scalar f12 = r(N)
display "above_green_2015 = " %20.6f f12
* f13 = n_2016; expected 782.0
quietly summarize value if role == "y2016"
scalar f13 = r(N)
display "n_2016 = " %20.6f f13
* f14 = above_green_2016; expected 23.0
quietly summarize value if role == "g2016"
scalar f14 = r(N)
display "above_green_2016 = " %20.6f f14
* f15 = n_2017; expected 614.0
quietly summarize value if role == "y2017"
scalar f15 = r(N)
display "n_2017 = " %20.6f f15
* f16 = above_green_2017; expected 33.0
quietly summarize value if role == "g2017"
scalar f16 = r(N)
display "above_green_2017 = " %20.6f f16
* f17 = n_2018; expected 519.0
quietly summarize value if role == "y2018"
scalar f17 = r(N)
display "n_2018 = " %20.6f f17
* f18 = above_green_2018; expected 18.0
quietly summarize value if role == "g2018"
scalar f18 = r(N)
display "above_green_2018 = " %20.6f f18
* f19 = n_2019; expected 395.0
quietly summarize value if role == "y2019"
scalar f19 = r(N)
display "n_2019 = " %20.6f f19
* f20 = above_green_2019; expected 3.0
quietly summarize value if role == "g2019"
scalar f20 = r(N)
display "above_green_2019 = " %20.6f f20
* f21 = n_2020; expected 295.0
quietly summarize value if role == "y2020"
scalar f21 = r(N)
display "n_2020 = " %20.6f f21
* f22 = above_green_2020; expected 7.0
quietly summarize value if role == "g2020"
scalar f22 = r(N)
display "above_green_2020 = " %20.6f f22
* f23 = n_2021; expected 281.0
quietly summarize value if role == "y2021"
scalar f23 = r(N)
display "n_2021 = " %20.6f f23
* f24 = above_green_2021; expected 5.0
quietly summarize value if role == "g2021"
scalar f24 = r(N)
display "above_green_2021 = " %20.6f f24
* f25 = n_2022; expected 402.0
quietly summarize value if role == "y2022"
scalar f25 = r(N)
display "n_2022 = " %20.6f f25
* f26 = above_green_2022; expected 9.0
quietly summarize value if role == "g2022"
scalar f26 = r(N)
display "above_green_2022 = " %20.6f f26
* f27 = n_2023; expected 467.0
quietly summarize value if role == "y2023"
scalar f27 = r(N)
display "n_2023 = " %20.6f f27
* f28 = above_green_2023; expected 22.0
quietly summarize value if role == "g2023"
scalar f28 = r(N)
display "above_green_2023 = " %20.6f f28
* f29 = n_2024; expected 523.0
quietly summarize value if role == "y2024"
scalar f29 = r(N)
display "n_2024 = " %20.6f f29
* f30 = above_green_2024; expected 14.0
quietly summarize value if role == "g2024"
scalar f30 = r(N)
display "above_green_2024 = " %20.6f f30
* f31 = n_2025; expected 124.0
quietly summarize value if role == "y2025"
scalar f31 = r(N)
display "n_2025 = " %20.6f f31
* f32 = above_green_2025; expected 9.0
quietly summarize value if role == "g2025"
scalar f32 = r(N)
display "above_green_2025 = " %20.6f f32
