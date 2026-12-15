* Reprint the figures of question q227 of chain 920 from q227.csv (Stata; not run here).
* On last winter's coldest day, how much of the country's power came from coal, against an ordinary winter day?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q227.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hdd_max; expected 41.0
quietly summarize value if role == "hdd_all"
scalar f1 = r(max)
display "hdd_max = " %20.6f f1
* f2 = hdd_cold; expected 41.0
quietly summarize value if role == "hdd_cold"
assert r(N) == 1
scalar f2 = r(mean)
display "hdd_cold = " %20.6f f2
* f3 = hdd_ord; expected 26.0
quietly summarize value if role == "hdd_ord"
scalar f3 = r(mean)
display "hdd_ord = " %20.6f f3
* f4 = coal_cold_mwh; expected 2877034.0
quietly summarize value if role == "coal_cold"
scalar f4 = r(sum)
display "coal_cold_mwh = " %20.6f f4
* f5 = all_cold_mwh; expected 13042653.0
quietly summarize value if role == "all_cold"
scalar f5 = r(sum)
display "all_cold_mwh = " %20.6f f5
* f6 = coal_cold_pct; expected 22.058656317851895
scalar f6 = f4/f5*100
display "coal_cold_pct = " %20.6f f6
* f7 = coal_ord2_mwh; expected 3905200.0
quietly summarize value if role == "coal_ord"
scalar f7 = r(sum)
display "coal_ord2_mwh = " %20.6f f7
* f8 = all_ord2_mwh; expected 22235282.0
quietly summarize value if role == "all_ord"
scalar f8 = r(sum)
display "all_ord2_mwh = " %20.6f f8
* f9 = coal_ord_pct; expected 17.563078354481853
scalar f9 = f7/f8*100
display "coal_ord_pct = " %20.6f f9
* f10 = coal_ord_mwh; expected 1952600.0
scalar f10 = f7*0.5
display "coal_ord_mwh = " %20.6f f10
* f11 = coal_mwh_pct; expected 47.343746799139616
scalar f11 = (f4/f10-1)*100
display "coal_mwh_pct = " %20.6f f11
* f12 = gas_cold_mwh; expected 5396459.0
quietly summarize value if role == "gas_cold"
scalar f12 = r(sum)
display "gas_cold_mwh = " %20.6f f12
* f13 = gas_cold_pct; expected 41.37547015933031
scalar f13 = f12/f5*100
display "gas_cold_pct = " %20.6f f13
* f14 = gas_ord2_mwh; expected 8163542.0
quietly summarize value if role == "gas_ord"
scalar f14 = r(sum)
display "gas_ord2_mwh = " %20.6f f14
* f15 = gas_ord_pct; expected 36.71436233639852
scalar f15 = f14/f8*100
display "gas_ord_pct = " %20.6f f15
* f16 = all_ord_mwh; expected 11117641.0
scalar f16 = f8*0.5
display "all_ord_mwh = " %20.6f f16
* f17 = all_mwh_pct; expected 17.31493218750273
scalar f17 = (f5/f16-1)*100
display "all_mwh_pct = " %20.6f f17
