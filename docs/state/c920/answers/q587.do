* Reprint the figures of question q587 of chain 920 from q587.csv (Stata; not run here).
* Does Hong Kong use more electricity in summer or in winter?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q587.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = total_summer_mean_mwh; expected 4662644.666666667
quietly summarize value if role == "tot_s"
scalar f1 = r(mean)
display "total_summer_mean_mwh = " %20.6f f1
* f2 = total_winter_mean_mwh; expected 2992471.6666666665
quietly summarize value if role == "tot_w"
scalar f2 = r(mean)
display "total_winter_mean_mwh = " %20.6f f2
* f3 = total_ratio_summer_winter; expected 1.5581249168051161
scalar f3 = f1/f2
display "total_ratio_summer_winter = " %20.6f f3
* f4 = domestic_summer_mean_mwh; expected 1379841.6666666667
quietly summarize value if role == "dom_s"
scalar f4 = r(mean)
display "domestic_summer_mean_mwh = " %20.6f f4
* f5 = domestic_winter_mean_mwh; expected 710811.0
quietly summarize value if role == "dom_w"
scalar f5 = r(mean)
display "domestic_winter_mean_mwh = " %20.6f f5
* f6 = domestic_ratio_summer_winter; expected 1.9412215999283449
scalar f6 = f4/f5
display "domestic_ratio_summer_winter = " %20.6f f6
* f7 = months_2025; expected 12.0
quietly summarize value if role == "tot_y"
scalar f7 = r(N)
display "months_2025 = " %20.6f f7
* f8 = top_month; expected 07
quietly summarize value if role == "tot_y"
levelsof label if role == "tot_y" & value == r(max), local(f8) clean
display "top_month = `f8'"
* f9 = low_month; expected 02
quietly summarize value if role == "tot_y"
levelsof label if role == "tot_y" & value == r(min), local(f9) clean
display "low_month = `f9'"
