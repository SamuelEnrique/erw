* Reprint the figures of question q644 of chain 920 from q644.csv (Stata; not run here).
* On winter days, do Texas's grid batteries give the most power back in the morning or in the evening, against summer days?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q644.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = feb_top_label; expected 18
quietly summarize value if role == "feb"
levelsof label if role == "feb" & value == r(max), local(f1) clean
display "feb_top_label = `f1'"
* f2 = feb_top_mwh; expected 4908.327604749999
quietly summarize value if role == "feb"
scalar f2 = r(max)
display "feb_top_mwh = " %20.6f f2
* f3 = feb_morning_label; expected 7
quietly summarize value if role == "feb_m"
levelsof label if role == "feb_m" & value == r(max), local(f3) clean
display "feb_morning_label = `f3'"
* f4 = feb_morning_mwh; expected 2539.4605681785715
quietly summarize value if role == "feb_m"
scalar f4 = r(max)
display "feb_morning_mwh = " %20.6f f4
* f5 = feb_evening_label; expected 18
quietly summarize value if role == "feb_e"
levelsof label if role == "feb_e" & value == r(max), local(f5) clean
display "feb_evening_label = `f5'"
* f6 = feb_evening_mwh; expected 4908.327604749999
quietly summarize value if role == "feb_e"
scalar f6 = r(max)
display "feb_evening_mwh = " %20.6f f6
* f7 = sum_top_label; expected 20
quietly summarize value if role == "sum"
levelsof label if role == "sum" & value == r(max), local(f7) clean
display "sum_top_label = `f7'"
* f8 = sum_top_mwh; expected 7680.135613147728
quietly summarize value if role == "sum"
scalar f8 = r(max)
display "sum_top_mwh = " %20.6f f8
* f9 = sum_morning_label; expected 6
quietly summarize value if role == "sum_m"
levelsof label if role == "sum_m" & value == r(max), local(f9) clean
display "sum_morning_label = `f9'"
* f10 = sum_morning_mwh; expected 818.3396836818182
quietly summarize value if role == "sum_m"
scalar f10 = r(max)
display "sum_morning_mwh = " %20.6f f10
* f11 = sum_evening_label; expected 20
quietly summarize value if role == "sum_e"
levelsof label if role == "sum_e" & value == r(max), local(f11) clean
display "sum_evening_label = `f11'"
* f12 = sum_evening_mwh; expected 7680.135613147728
quietly summarize value if role == "sum_e"
scalar f12 = r(max)
display "sum_evening_mwh = " %20.6f f12
