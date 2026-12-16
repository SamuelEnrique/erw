* Reprint the figures of question q622 of chain 920 from q622.csv (Stata; not run here).
* Do America's refineries make more diesel, against gasoline, in winter than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q622.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = w_d; expected 15174.0
quietly summarize value if role == "w_d"
scalar f1 = r(sum)
display "w_d = " %20.6f f1
* f2 = w_g; expected 27352.0
quietly summarize value if role == "w_g"
scalar f2 = r(sum)
display "w_g = " %20.6f f2
* f3 = winter_ratio; expected 0.5547674758701374
scalar f3 = f1/f2
display "winter_ratio = " %20.6f f3
* f4 = winter_distillate_kbd; expected 5058.0
quietly summarize value if role == "w_d"
scalar f4 = r(mean)
display "winter_distillate_kbd = " %20.6f f4
* f5 = s_d; expected 15624.0
quietly summarize value if role == "s_d"
scalar f5 = r(sum)
display "s_d = " %20.6f f5
* f6 = s_g; expected 28998.0
quietly summarize value if role == "s_g"
scalar f6 = r(sum)
display "s_g = " %20.6f f6
* f7 = summer_ratio; expected 0.5387957790192427
scalar f7 = f5/f6
display "summer_ratio = " %20.6f f7
* f8 = summer_distillate_kbd; expected 5208.0
quietly summarize value if role == "s_d"
scalar f8 = r(mean)
display "summer_distillate_kbd = " %20.6f f8
* f9 = max_distillate_month; expected 2018-12
quietly summarize value if role == "d_all"
levelsof label if role == "d_all" & value == r(max), local(f9) clean
display "max_distillate_month = `f9'"
* f10 = max_distillate_kbd; expected 5576.0
quietly summarize value if role == "d_all"
scalar f10 = r(max)
display "max_distillate_kbd = " %20.6f f10
