* Reprint the figures of question q293 of chain 920 from q293.csv (Stata; not run here).
* How much more does a gallon of regular gasoline cost on the West Coast than on the Gulf Coast?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q293.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = US_2025; expected 3.097480769230769
quietly summarize value if role == "US_2025"
scalar f1 = r(mean)
display "US_2025 = " %20.6f f1
* f2 = East_Coast_2025; expected 2.980173076923077
quietly summarize value if role == "East Coast_2025"
scalar f2 = r(mean)
display "East_Coast_2025 = " %20.6f f2
* f3 = Midwest_2025; expected 2.9441346153846153
quietly summarize value if role == "Midwest_2025"
scalar f3 = r(mean)
display "Midwest_2025 = " %20.6f f3
* f4 = Gulf_Coast_2025; expected 2.677057692307692
quietly summarize value if role == "Gulf Coast_2025"
scalar f4 = r(mean)
display "Gulf_Coast_2025 = " %20.6f f4
* f5 = Rocky_Mountain_2025; expected 3.021826923076923
quietly summarize value if role == "Rocky Mountain_2025"
scalar f5 = r(mean)
display "Rocky_Mountain_2025 = " %20.6f f5
* f6 = West_Coast_2025; expected 4.094096153846154
quietly summarize value if role == "West Coast_2025"
scalar f6 = r(mean)
display "West_Coast_2025 = " %20.6f f6
* f7 = California_2025; expected 4.4096730769230765
quietly summarize value if role == "California_2025"
scalar f7 = r(mean)
display "California_2025 = " %20.6f f7
* f8 = West_Coast_without_California_2025; expected 3.748673076923077
quietly summarize value if role == "West Coast without California_2025"
scalar f8 = r(mean)
display "West_Coast_without_California_2025 = " %20.6f f8
* f9 = gap_2025; expected 1.417038461538462
scalar f9 = f6-f4
display "gap_2025 = " %20.6f f9
* f10 = gap_pct_2025; expected 52.932682982896
scalar f10 = (f6/f4-1)*100
display "gap_pct_2025 = " %20.6f f10
* f11 = US_2026; expected 3.854428571428571
quietly summarize value if role == "US_2026"
scalar f11 = r(mean)
display "US_2026 = " %20.6f f11
* f12 = East_Coast_2026; expected 3.722387755102041
quietly summarize value if role == "East Coast_2026"
scalar f12 = r(mean)
display "East_Coast_2026 = " %20.6f f12
* f13 = Midwest_2026; expected 3.6573877551020404
quietly summarize value if role == "Midwest_2026"
scalar f13 = r(mean)
display "Midwest_2026 = " %20.6f f13
* f14 = Gulf_Coast_2026; expected 3.399714285714286
quietly summarize value if role == "Gulf Coast_2026"
scalar f14 = r(mean)
display "Gulf_Coast_2026 = " %20.6f f14
* f15 = Rocky_Mountain_2026; expected 3.794204081632653
quietly summarize value if role == "Rocky Mountain_2026"
scalar f15 = r(mean)
display "Rocky_Mountain_2026 = " %20.6f f15
* f16 = West_Coast_2026; expected 4.986979591836735
quietly summarize value if role == "West Coast_2026"
scalar f16 = r(mean)
display "West_Coast_2026 = " %20.6f f16
* f17 = California_2026; expected 5.365285714285714
quietly summarize value if role == "California_2026"
scalar f17 = r(mean)
display "California_2026 = " %20.6f f17
* f18 = West_Coast_without_California_2026; expected 4.538755102040817
quietly summarize value if role == "West Coast without California_2026"
scalar f18 = r(mean)
display "West_Coast_without_California_2026 = " %20.6f f18
* f19 = gap_2026; expected 1.587265306122449
scalar f19 = f16-f14
display "gap_2026 = " %20.6f f19
* f20 = gap_pct_2026; expected 46.68819708739029
scalar f20 = (f16/f14-1)*100
display "gap_pct_2026 = " %20.6f f20
