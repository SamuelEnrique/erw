* Reprint the figures of question q103 of chain 920 from q103.csv (Stata; not run here).
* Are more of the country's nuclear reactors switched off in the weeks around Christmas than in summer?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q103.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = out_hol24_mw; expected 2275.169
quietly summarize value if role == "out_hol24"
scalar f1 = r(mean)
display "out_hol24_mw = " %20.6f f1
* f2 = cap_hol24_mw; expected 99141.65294117648
quietly summarize value if role == "cap_hol24"
scalar f2 = r(mean)
display "cap_hol24_mw = " %20.6f f2
* f3 = out_hol24_pct; expected 2.2948669227352116
scalar f3 = f1/f2*100
display "out_hol24_pct = " %20.6f f3
* f4 = days_hol24; expected 17.0
quietly summarize value if role == "out_hol24"
scalar f4 = r(N)
display "days_hol24 = " %20.6f f4
* f5 = out_hol25_mw; expected 2322.3962352941176
quietly summarize value if role == "out_hol25"
scalar f5 = r(mean)
display "out_hol25_mw = " %20.6f f5
* f6 = cap_hol25_mw; expected 100056.7
quietly summarize value if role == "cap_hol25"
scalar f6 = r(mean)
display "cap_hol25_mw = " %20.6f f6
* f7 = out_hol25_pct; expected 2.321080182830453
scalar f7 = f5/f6*100
display "out_hol25_pct = " %20.6f f7
* f8 = days_hol25; expected 17.0
quietly summarize value if role == "out_hol25"
scalar f8 = r(N)
display "days_hol25 = " %20.6f f8
* f9 = out_sum25_mw; expected 1606.557870967742
quietly summarize value if role == "out_sum25"
scalar f9 = r(mean)
display "out_sum25_mw = " %20.6f f9
* f10 = cap_sum25_mw; expected 96852.0
quietly summarize value if role == "cap_sum25"
scalar f10 = r(mean)
display "cap_sum25_mw = " %20.6f f10
* f11 = out_sum25_pct; expected 1.65877614398024
scalar f11 = f9/f10*100
display "out_sum25_pct = " %20.6f f11
* f12 = days_sum25; expected 62.0
quietly summarize value if role == "out_sum25"
scalar f12 = r(N)
display "days_sum25 = " %20.6f f12
* f13 = out_sum26_mw; expected 2008.2970806451613
quietly summarize value if role == "out_sum26"
scalar f13 = r(mean)
display "out_sum26_mw = " %20.6f f13
* f14 = cap_sum26_mw; expected 97620.5
quietly summarize value if role == "cap_sum26"
scalar f14 = r(mean)
display "cap_sum26_mw = " %20.6f f14
* f15 = out_sum26_pct; expected 2.057249328414791
scalar f15 = f13/f14*100
display "out_sum26_pct = " %20.6f f15
* f16 = days_sum26; expected 62.0
quietly summarize value if role == "out_sum26"
scalar f16 = r(N)
display "days_sum26 = " %20.6f f16
* f17 = out_spr26_mw; expected 17669.663147540985
quietly summarize value if role == "out_spr26"
scalar f17 = r(mean)
display "out_spr26_mw = " %20.6f f17
* f18 = cap_spr26_mw; expected 98858.56885245902
quietly summarize value if role == "cap_spr26"
scalar f18 = r(mean)
display "cap_spr26_mw = " %20.6f f18
* f19 = out_spr26_pct; expected 17.87367888555213
scalar f19 = f17/f18*100
display "out_spr26_pct = " %20.6f f19
* f20 = days_spr26; expected 61.0
quietly summarize value if role == "out_spr26"
scalar f20 = r(N)
display "days_spr26 = " %20.6f f20
