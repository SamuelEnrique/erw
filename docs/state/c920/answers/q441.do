* Reprint the figures of question q441 of chain 920 from q441.csv (Stata; not run here).
* When the Christmas lights go on at five in the evening, how much CO2 comes with each extra kilowatt-hour, against the same kilowatt-hour at one in the afternoon?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q441.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = dec_17_texas; expected 555.5163580645161
quietly summarize value if role == "dec17_texas"
scalar f1 = r(mean)
display "dec_17_texas = " %20.6f f1
* f2 = dec_13_texas; expected 520.8695322580645
quietly summarize value if role == "dec13_texas"
scalar f2 = r(mean)
display "dec_13_texas = " %20.6f f2
* f3 = dec_ratio_texas; expected 1.0665172824685123
scalar f3 = f1/f2
display "dec_ratio_texas = " %20.6f f3
* f4 = days_texas; expected 31.0
quietly summarize value if role == "dec17_texas"
scalar f4 = r(N)
display "days_texas = " %20.6f f4
* f5 = year_mean_texas; expected 557.0070069634703
quietly summarize value if role == "year_texas"
scalar f5 = r(mean)
display "year_mean_texas = " %20.6f f5
* f6 = dec_17_california; expected 438.4561677419355
quietly summarize value if role == "dec17_california"
scalar f6 = r(mean)
display "dec_17_california = " %20.6f f6
* f7 = dec_13_california; expected 422.2819096774194
quietly summarize value if role == "dec13_california"
scalar f7 = r(mean)
display "dec_13_california = " %20.6f f7
* f8 = dec_ratio_california; expected 1.0383020387420139
scalar f8 = f6/f7
display "dec_ratio_california = " %20.6f f8
* f9 = days_california; expected 31.0
quietly summarize value if role == "dec17_california"
scalar f9 = r(N)
display "days_california = " %20.6f f9
* f10 = year_mean_california; expected 428.7962460844749
quietly summarize value if role == "year_california"
scalar f10 = r(mean)
display "year_mean_california = " %20.6f f10
