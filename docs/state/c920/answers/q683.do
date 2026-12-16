* Reprint the figures of question q683 of chain 920 from q683.csv (Stata; not run here).
* What did Texas's grid pay for reserve power in the coldest week of last winter, against an ordinary winter week?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q683.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = REGUP_week_mean; expected 26.708511904761902
quietly summarize value if role == "REGUP_w"
scalar f1 = r(mean)
display "REGUP_week_mean = " %20.6f f1
* f2 = REGUP_rest_mean; expected 1.8622489959839357
quietly summarize value if role == "REGUP_r"
scalar f2 = r(mean)
display "REGUP_rest_mean = " %20.6f f2
* f3 = REGUP_ratio; expected 14.342073461905787
scalar f3 = f1/f2
display "REGUP_ratio = " %20.6f f3
* f4 = REGUP_week_hours; expected 168.0
quietly summarize value if role == "REGUP_w"
scalar f4 = r(N)
display "REGUP_week_hours = " %20.6f f4
* f5 = REGDN_week_mean; expected 4.447916666666667
quietly summarize value if role == "REGDN_w"
scalar f5 = r(mean)
display "REGDN_week_mean = " %20.6f f5
* f6 = REGDN_rest_mean; expected 1.3841315261044178
quietly summarize value if role == "REGDN_r"
scalar f6 = r(mean)
display "REGDN_rest_mean = " %20.6f f6
* f7 = REGDN_ratio; expected 3.213507230187256
scalar f7 = f5/f6
display "REGDN_ratio = " %20.6f f7
* f8 = REGDN_week_hours; expected 168.0
quietly summarize value if role == "REGDN_w"
scalar f8 = r(N)
display "REGDN_week_hours = " %20.6f f8
* f9 = RRS_week_mean; expected 27.542916666666667
quietly summarize value if role == "RRS_w"
scalar f9 = r(mean)
display "RRS_week_mean = " %20.6f f9
* f10 = RRS_rest_mean; expected 1.450035140562249
quietly summarize value if role == "RRS_r"
scalar f10 = r(mean)
display "RRS_rest_mean = " %20.6f f10
* f11 = RRS_ratio; expected 18.994654609533768
scalar f11 = f9/f10
display "RRS_ratio = " %20.6f f11
* f12 = RRS_week_hours; expected 168.0
quietly summarize value if role == "RRS_w"
scalar f12 = r(N)
display "RRS_week_hours = " %20.6f f12
* f13 = NSPIN_week_mean; expected 32.74166666666667
quietly summarize value if role == "NSPIN_w"
scalar f13 = r(mean)
display "NSPIN_week_mean = " %20.6f f13
* f14 = NSPIN_rest_mean; expected 2.9427911646586344
quietly summarize value if role == "NSPIN_r"
scalar f14 = r(mean)
display "NSPIN_rest_mean = " %20.6f f14
* f15 = NSPIN_ratio; expected 11.126058505230262
scalar f15 = f13/f14
display "NSPIN_ratio = " %20.6f f15
* f16 = NSPIN_week_hours; expected 168.0
quietly summarize value if role == "NSPIN_w"
scalar f16 = r(N)
display "NSPIN_week_hours = " %20.6f f16
* f17 = ECRS_week_mean; expected 30.701428571428572
quietly summarize value if role == "ECRS_w"
scalar f17 = r(mean)
display "ECRS_week_mean = " %20.6f f17
* f18 = ECRS_rest_mean; expected 1.4503765060240965
quietly summarize value if role == "ECRS_r"
scalar f18 = r(mean)
display "ECRS_rest_mean = " %20.6f f18
* f19 = ECRS_ratio; expected 21.167902571443403
scalar f19 = f17/f18
display "ECRS_ratio = " %20.6f f19
* f20 = ECRS_week_hours; expected 168.0
quietly summarize value if role == "ECRS_w"
scalar f20 = r(N)
display "ECRS_week_hours = " %20.6f f20
