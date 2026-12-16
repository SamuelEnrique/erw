* Reprint the figures of question q684 of chain 920 from q684.csv (Stata; not run here).
* Does Canada sell the US more electricity in winter or in summer, and by how much?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q684.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = exp_winter_months; expected 30.0
quietly summarize value if role == "exp_w"
scalar f1 = r(N)
display "exp_winter_months = " %20.6f f1
* f2 = exp_summer_months; expected 30.0
quietly summarize value if role == "exp_s"
scalar f2 = r(N)
display "exp_summer_months = " %20.6f f2
* f3 = exp_winter_mean; expected 4837012.333333333
quietly summarize value if role == "exp_w"
scalar f3 = r(mean)
display "exp_winter_mean = " %20.6f f3
* f4 = exp_summer_mean; expected 5676543.8
quietly summarize value if role == "exp_s"
scalar f4 = r(mean)
display "exp_summer_mean = " %20.6f f4
* f5 = exp_winter_over_summer; expected 0.8521051723996798
scalar f5 = f3/f4
display "exp_winter_over_summer = " %20.6f f5
* f6 = exp_winter2526; expected 9066882.0
quietly summarize value if role == "exp_w26"
scalar f6 = r(sum)
display "exp_winter2526 = " %20.6f f6
* f7 = exp_summer2025; expected 8631030.0
quietly summarize value if role == "exp_s25"
scalar f7 = r(sum)
display "exp_summer2025 = " %20.6f f7
* f8 = imp_winter_months; expected 30.0
quietly summarize value if role == "imp_w"
scalar f8 = r(N)
display "imp_winter_months = " %20.6f f8
* f9 = imp_summer_months; expected 30.0
quietly summarize value if role == "imp_s"
scalar f9 = r(N)
display "imp_summer_months = " %20.6f f9
* f10 = imp_winter_mean; expected 1341752.8666666667
quietly summarize value if role == "imp_w"
scalar f10 = r(mean)
display "imp_winter_mean = " %20.6f f10
* f11 = imp_summer_mean; expected 1150260.9333333333
quietly summarize value if role == "imp_s"
scalar f11 = r(mean)
display "imp_summer_mean = " %20.6f f11
* f12 = imp_winter_over_summer; expected 1.1664769512587114
scalar f12 = f10/f11
display "imp_winter_over_summer = " %20.6f f12
* f13 = imp_winter2526; expected 7655058.0
quietly summarize value if role == "imp_w26"
scalar f13 = r(sum)
display "imp_winter2526 = " %20.6f f13
* f14 = imp_summer2025; expected 6113531.0
quietly summarize value if role == "imp_s25"
scalar f14 = r(sum)
display "imp_summer2025 = " %20.6f f14
