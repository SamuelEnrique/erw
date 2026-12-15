* Reprint the figures of question q188 of chain 920 from q188.csv (Stata; not run here).
* Which day of the week does the country use the least electricity, and how much less than a weekday?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q188.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = Mon; expected 11940489.5
quietly summarize value if role == "Mon"
scalar f1 = r(mean)
display "Mon = " %20.6f f1
* f2 = Tue; expected 12070841.134615384
quietly summarize value if role == "Tue"
scalar f2 = r(mean)
display "Tue = " %20.6f f2
* f3 = Wed; expected 12011155.20754717
quietly summarize value if role == "Wed"
scalar f3 = r(mean)
display "Wed = " %20.6f f3
* f4 = Thu; expected 11986413.557692308
quietly summarize value if role == "Thu"
scalar f4 = r(mean)
display "Thu = " %20.6f f4
* f5 = Fri; expected 11859494.096153846
quietly summarize value if role == "Fri"
scalar f5 = r(mean)
display "Fri = " %20.6f f5
* f6 = Sat; expected 11320723.461538462
quietly summarize value if role == "Sat"
scalar f6 = r(mean)
display "Sat = " %20.6f f6
* f7 = Sun; expected 11239668.653846154
quietly summarize value if role == "Sun"
scalar f7 = r(mean)
display "Sun = " %20.6f f7
* f8 = Mon_n; expected 52.0
quietly summarize value if role == "Mon"
scalar f8 = r(N)
display "Mon_n = " %20.6f f8
* f9 = Tue_n; expected 52.0
quietly summarize value if role == "Tue"
scalar f9 = r(N)
display "Tue_n = " %20.6f f9
* f10 = Wed_n; expected 53.0
quietly summarize value if role == "Wed"
scalar f10 = r(N)
display "Wed_n = " %20.6f f10
* f11 = Thu_n; expected 52.0
quietly summarize value if role == "Thu"
scalar f11 = r(N)
display "Thu_n = " %20.6f f11
* f12 = Fri_n; expected 52.0
quietly summarize value if role == "Fri"
scalar f12 = r(N)
display "Fri_n = " %20.6f f12
* f13 = Sat_n; expected 52.0
quietly summarize value if role == "Sat"
scalar f13 = r(N)
display "Sat_n = " %20.6f f13
* f14 = Sun_n; expected 52.0
quietly summarize value if role == "Sun"
scalar f14 = r(N)
display "Sun_n = " %20.6f f14
* f15 = wkday; expected 11973822.287356323
quietly summarize value if role == "wkday"
scalar f15 = r(mean)
display "wkday = " %20.6f f15
* f16 = sun_vs_wkday; expected -6.13132227864609
scalar f16 = (f7/f15-1)*100
display "sun_vs_wkday = " %20.6f f16
* f17 = sat_vs_wkday; expected -5.454388833776969
scalar f17 = (f6/f15-1)*100
display "sat_vs_wkday = " %20.6f f17
* f18 = sun_vs_sat; expected -0.7159861113796073
scalar f18 = (f7/f6-1)*100
display "sun_vs_sat = " %20.6f f18
