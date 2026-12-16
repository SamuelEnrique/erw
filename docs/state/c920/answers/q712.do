* Reprint the figures of question q712 of chain 920 from q712.csv (Stata; not run here).
* How much of the price of power at the hubs was paid for crowded wires in December, against July?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q712.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = hours_SPPNORTH_HUB_202507; expected 744.0
quietly summarize value if role == "cg_SPPNORTH_HUB_202507"
scalar f1 = r(N)
display "hours_SPPNORTH_HUB_202507 = " %20.6f f1
* f2 = mean_cong_SPPNORTH_HUB_202507; expected 0.6817872311827957
quietly summarize value if role == "cg_SPPNORTH_HUB_202507"
scalar f2 = r(mean)
display "mean_cong_SPPNORTH_HUB_202507 = " %20.6f f2
* f3 = mean_lmp_SPPNORTH_HUB_202507; expected 37.31248225806451
quietly summarize value if role == "lmp_SPPNORTH_HUB_202507"
scalar f3 = r(mean)
display "mean_lmp_SPPNORTH_HUB_202507 = " %20.6f f3
* f4 = hours_SPPNORTH_HUB_202512; expected 744.0
quietly summarize value if role == "cg_SPPNORTH_HUB_202512"
scalar f4 = r(N)
display "hours_SPPNORTH_HUB_202512 = " %20.6f f4
* f5 = mean_cong_SPPNORTH_HUB_202512; expected 0.13445013440860215
quietly summarize value if role == "cg_SPPNORTH_HUB_202512"
scalar f5 = r(mean)
display "mean_cong_SPPNORTH_HUB_202512 = " %20.6f f5
* f6 = mean_lmp_SPPNORTH_HUB_202512; expected 29.80260887096774
quietly summarize value if role == "lmp_SPPNORTH_HUB_202512"
scalar f6 = r(mean)
display "mean_lmp_SPPNORTH_HUB_202512 = " %20.6f f6
* f7 = hours_SPPSOUTH_HUB_202507; expected 744.0
quietly summarize value if role == "cg_SPPSOUTH_HUB_202507"
scalar f7 = r(N)
display "hours_SPPSOUTH_HUB_202507 = " %20.6f f7
* f8 = mean_cong_SPPSOUTH_HUB_202507; expected -0.23595994623655916
quietly summarize value if role == "cg_SPPSOUTH_HUB_202507"
scalar f8 = r(mean)
display "mean_cong_SPPSOUTH_HUB_202507 = " %20.6f f8
* f9 = mean_lmp_SPPSOUTH_HUB_202507; expected 35.73068844086021
quietly summarize value if role == "lmp_SPPSOUTH_HUB_202507"
scalar f9 = r(mean)
display "mean_lmp_SPPSOUTH_HUB_202507 = " %20.6f f9
* f10 = hours_SPPSOUTH_HUB_202512; expected 744.0
quietly summarize value if role == "cg_SPPSOUTH_HUB_202512"
scalar f10 = r(N)
display "hours_SPPSOUTH_HUB_202512 = " %20.6f f10
* f11 = mean_cong_SPPSOUTH_HUB_202512; expected -3.647527822580645
quietly summarize value if role == "cg_SPPSOUTH_HUB_202512"
scalar f11 = r(mean)
display "mean_cong_SPPSOUTH_HUB_202512 = " %20.6f f11
* f12 = mean_lmp_SPPSOUTH_HUB_202512; expected 25.62593817204301
quietly summarize value if role == "lmp_SPPSOUTH_HUB_202512"
scalar f12 = r(mean)
display "mean_lmp_SPPSOUTH_HUB_202512 = " %20.6f f12
* f13 = hours_TH_NP15_GEN-APND_202507; expected 744.0
quietly summarize value if role == "cg_TH_NP15_GEN-APND_202507"
scalar f13 = r(N)
display "hours_TH_NP15_GEN-APND_202507 = " %20.6f f13
* f14 = mean_cong_TH_NP15_GEN-APND_202507; expected -0.2707374731182796
quietly summarize value if role == "cg_TH_NP15_GEN-APND_202507"
scalar f14 = r(mean)
display "mean_cong_TH_NP15_GEN-APND_202507 = " %20.6f f14
* f15 = mean_lmp_TH_NP15_GEN-APND_202507; expected 37.77141985215054
quietly summarize value if role == "lmp_TH_NP15_GEN-APND_202507"
scalar f15 = r(mean)
display "mean_lmp_TH_NP15_GEN-APND_202507 = " %20.6f f15
* f16 = hours_TH_NP15_GEN-APND_202512; expected 744.0
quietly summarize value if role == "cg_TH_NP15_GEN-APND_202512"
scalar f16 = r(N)
display "hours_TH_NP15_GEN-APND_202512 = " %20.6f f16
* f17 = mean_cong_TH_NP15_GEN-APND_202512; expected 0.5172652284946236
quietly summarize value if role == "cg_TH_NP15_GEN-APND_202512"
scalar f17 = r(mean)
display "mean_cong_TH_NP15_GEN-APND_202512 = " %20.6f f17
* f18 = mean_lmp_TH_NP15_GEN-APND_202512; expected 40.67597033602151
quietly summarize value if role == "lmp_TH_NP15_GEN-APND_202512"
scalar f18 = r(mean)
display "mean_lmp_TH_NP15_GEN-APND_202512 = " %20.6f f18
* f19 = hours_TH_SP15_GEN-APND_202507; expected 744.0
quietly summarize value if role == "cg_TH_SP15_GEN-APND_202507"
scalar f19 = r(N)
display "hours_TH_SP15_GEN-APND_202507 = " %20.6f f19
* f20 = mean_cong_TH_SP15_GEN-APND_202507; expected -1.6497949596774193
quietly summarize value if role == "cg_TH_SP15_GEN-APND_202507"
scalar f20 = r(mean)
display "mean_cong_TH_SP15_GEN-APND_202507 = " %20.6f f20
* f21 = mean_lmp_TH_SP15_GEN-APND_202507; expected 35.793275389784945
quietly summarize value if role == "lmp_TH_SP15_GEN-APND_202507"
scalar f21 = r(mean)
display "mean_lmp_TH_SP15_GEN-APND_202507 = " %20.6f f21
* f22 = hours_TH_SP15_GEN-APND_202512; expected 744.0
quietly summarize value if role == "cg_TH_SP15_GEN-APND_202512"
scalar f22 = r(N)
display "hours_TH_SP15_GEN-APND_202512 = " %20.6f f22
* f23 = mean_cong_TH_SP15_GEN-APND_202512; expected -1.7147559139784945
quietly summarize value if role == "cg_TH_SP15_GEN-APND_202512"
scalar f23 = r(mean)
display "mean_cong_TH_SP15_GEN-APND_202512 = " %20.6f f23
* f24 = mean_lmp_TH_SP15_GEN-APND_202512; expected 36.64383680107527
quietly summarize value if role == "lmp_TH_SP15_GEN-APND_202512"
scalar f24 = r(mean)
display "mean_lmp_TH_SP15_GEN-APND_202512 = " %20.6f f24
* f25 = hours_TH_ZP26_GEN-APND_202507; expected 744.0
quietly summarize value if role == "cg_TH_ZP26_GEN-APND_202507"
scalar f25 = r(N)
display "hours_TH_ZP26_GEN-APND_202507 = " %20.6f f25
* f26 = mean_cong_TH_ZP26_GEN-APND_202507; expected -3.1096810215053763
quietly summarize value if role == "cg_TH_ZP26_GEN-APND_202507"
scalar f26 = r(mean)
display "mean_cong_TH_ZP26_GEN-APND_202507 = " %20.6f f26
* f27 = mean_lmp_TH_ZP26_GEN-APND_202507; expected 33.873377862903226
quietly summarize value if role == "lmp_TH_ZP26_GEN-APND_202507"
scalar f27 = r(mean)
display "mean_lmp_TH_ZP26_GEN-APND_202507 = " %20.6f f27
* f28 = hours_TH_ZP26_GEN-APND_202512; expected 744.0
quietly summarize value if role == "cg_TH_ZP26_GEN-APND_202512"
scalar f28 = r(N)
display "hours_TH_ZP26_GEN-APND_202512 = " %20.6f f28
* f29 = mean_cong_TH_ZP26_GEN-APND_202512; expected -0.8471515188172042
quietly summarize value if role == "cg_TH_ZP26_GEN-APND_202512"
scalar f29 = r(mean)
display "mean_cong_TH_ZP26_GEN-APND_202512 = " %20.6f f29
* f30 = mean_lmp_TH_ZP26_GEN-APND_202512; expected 37.78642951612903
quietly summarize value if role == "lmp_TH_ZP26_GEN-APND_202512"
scalar f30 = r(mean)
display "mean_lmp_TH_ZP26_GEN-APND_202512 = " %20.6f f30
