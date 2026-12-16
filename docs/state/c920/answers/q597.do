* Reprint the figures of question q597 of chain 920 from q597.csv (Stata; not run here).
* Which part of California's grid uses the most power at its winter peak, against its summer peak?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q597.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = pge_winter_peak_mw; expected 13707.0
quietly summarize value if role == "pge_winter"
scalar f1 = r(max)
display "pge_winter_peak_mw = " %20.6f f1
* f2 = pge_summer_peak_mw; expected 18875.0
quietly summarize value if role == "pge_summer"
scalar f2 = r(max)
display "pge_summer_peak_mw = " %20.6f f2
* f3 = pge_winter_over_summer_pct; expected 72.61986754966887
scalar f3 = f1/f2*100
display "pge_winter_over_summer_pct = " %20.6f f3
* f4 = sce_winter_peak_mw; expected 16569.0
quietly summarize value if role == "sce_winter"
scalar f4 = r(max)
display "sce_winter_peak_mw = " %20.6f f4
* f5 = sce_summer_peak_mw; expected 21966.0
quietly summarize value if role == "sce_summer"
scalar f5 = r(max)
display "sce_summer_peak_mw = " %20.6f f5
* f6 = sce_winter_over_summer_pct; expected 75.4302103250478
scalar f6 = f4/f5*100
display "sce_winter_over_summer_pct = " %20.6f f6
* f7 = sdge_winter_peak_mw; expected 3195.0
quietly summarize value if role == "sdge_winter"
scalar f7 = r(max)
display "sdge_winter_peak_mw = " %20.6f f7
* f8 = sdge_summer_peak_mw; expected 4022.0
quietly summarize value if role == "sdge_summer"
scalar f8 = r(max)
display "sdge_summer_peak_mw = " %20.6f f8
* f9 = sdge_winter_over_summer_pct; expected 79.43809050223769
scalar f9 = f7/f8*100
display "sdge_winter_over_summer_pct = " %20.6f f9
* f10 = mwd_winter_peak_mw; expected 167.0
quietly summarize value if role == "mwd_winter"
scalar f10 = r(max)
display "mwd_winter_peak_mw = " %20.6f f10
* f11 = mwd_summer_peak_mw; expected 290.0
quietly summarize value if role == "mwd_summer"
scalar f11 = r(max)
display "mwd_summer_peak_mw = " %20.6f f11
* f12 = mwd_winter_over_summer_pct; expected 57.58620689655173
scalar f12 = f10/f11*100
display "mwd_winter_over_summer_pct = " %20.6f f12
* f13 = vea_winter_peak_mw; expected 124.0
quietly summarize value if role == "vea_winter"
scalar f13 = r(max)
display "vea_winter_peak_mw = " %20.6f f13
* f14 = vea_summer_peak_mw; expected 148.0
quietly summarize value if role == "vea_summer"
scalar f14 = r(max)
display "vea_summer_peak_mw = " %20.6f f14
* f15 = vea_winter_over_summer_pct; expected 83.78378378378379
scalar f15 = f13/f14*100
display "vea_winter_over_summer_pct = " %20.6f f15
* f16 = system_winter_peak_mw; expected 31086.0
quietly summarize value if role == "system_winter"
scalar f16 = r(max)
display "system_winter_peak_mw = " %20.6f f16
* f17 = system_summer_peak_mw; expected 43921.0
quietly summarize value if role == "system_summer"
scalar f17 = r(max)
display "system_summer_peak_mw = " %20.6f f17
* f18 = system_winter_over_summer_pct; expected 70.77707702465791
scalar f18 = f16/f17*100
display "system_winter_over_summer_pct = " %20.6f f18
