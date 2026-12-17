* Reprint the figures of question q395 of chain 920 from q395.csv (Stata; not run here).
* How many miles of high-voltage power lines cross the country, and how many of them carry the highest voltages?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q395.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = km_all; expected 299994.05
quietly summarize value if role == "all"
scalar f1 = r(sum)
display "km_all = " %20.6f f1
* f2 = n_lines; expected 10692.0
quietly summarize value if role == "all"
scalar f2 = r(N)
display "n_lines = " %20.6f f2
* f3 = km_500_and_up; expected 50528.54
quietly summarize value if role == "hv"
scalar f3 = r(sum)
display "km_500_and_up = " %20.6f f3
* f4 = miles_all; expected 186407.66051260635
scalar f4 = f1*0.621371192237334
display "miles_all = " %20.6f f4
* f5 = miles_500_and_up; expected 31396.97914181182
scalar f5 = f3*0.621371192237334
display "miles_500_and_up = " %20.6f f5
* f6 = km_220_287; expected 141269.06
quietly summarize value if role == "v_220_287"
scalar f6 = r(sum)
display "km_220_287 = " %20.6f f6
* f7 = km_345; expected 105747.58
quietly summarize value if role == "v_345"
scalar f7 = r(sum)
display "km_345 = " %20.6f f7
* f8 = km_500; expected 46650.33
quietly summarize value if role == "v_500"
scalar f8 = r(sum)
display "km_500 = " %20.6f f8
* f9 = km_735; expected 3878.21
quietly summarize value if role == "v_735"
scalar f9 = r(sum)
display "km_735 = " %20.6f f9
* f10 = km_DC; expected 2448.87
quietly summarize value if role == "v_DC"
scalar f10 = r(sum)
display "km_DC = " %20.6f f10
