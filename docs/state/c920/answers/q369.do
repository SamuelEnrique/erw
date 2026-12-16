* Reprint the figures of question q369 of chain 920 from q369.csv (Stata; not run here).
* How many gas wells are producing in the US, against 2010, and how much does each make?
* The csv's first 9 lines are its provenance comment; its header is line 10.
import delimited using "q369.csv", clear varnames(10) rowrange(11) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = wells_2000; expected 341678.0
quietly summarize value if role == "w2000"
assert r(N) == 1
scalar f1 = r(mean)
display "wells_2000 = " %20.6f f1
* f2 = mmcf_2000; expected 19181980.0
quietly summarize value if role == "p2000"
assert r(N) == 1
scalar f2 = r(mean)
display "mmcf_2000 = " %20.6f f2
* f3 = mmcf_per_well_2000; expected 56.14051826573557
scalar f3 = f2/f1
display "mmcf_per_well_2000 = " %20.6f f3
* f4 = wells_2010; expected 487627.0
quietly summarize value if role == "w2010"
assert r(N) == 1
scalar f4 = r(mean)
display "wells_2010 = " %20.6f f4
* f5 = mmcf_2010; expected 21315507.0
quietly summarize value if role == "p2010"
assert r(N) == 1
scalar f5 = r(mean)
display "mmcf_2010 = " %20.6f f5
* f6 = mmcf_per_well_2010; expected 43.71272919670158
scalar f6 = f5/f4
display "mmcf_per_well_2010 = " %20.6f f6
* f7 = wells_2014; expected 586213.0
quietly summarize value if role == "w2014"
assert r(N) == 1
scalar f7 = r(mean)
display "wells_2014 = " %20.6f f7
* f8 = mmcf_2014; expected 25889605.0
quietly summarize value if role == "p2014"
assert r(N) == 1
scalar f8 = r(mean)
display "mmcf_2014 = " %20.6f f8
* f9 = mmcf_per_well_2014; expected 44.16416046727043
scalar f9 = f8/f7
display "mmcf_per_well_2014 = " %20.6f f9
* f10 = wells_2020; expected 483326.0
quietly summarize value if role == "w2020"
assert r(N) == 1
scalar f10 = r(mean)
display "wells_2020 = " %20.6f f10
* f11 = mmcf_2020; expected 33811129.0
quietly summarize value if role == "p2020"
assert r(N) == 1
scalar f11 = r(mean)
display "mmcf_2020 = " %20.6f f11
* f12 = mmcf_per_well_2020; expected 69.95512138804865
scalar f12 = f11/f10
display "mmcf_per_well_2020 = " %20.6f f12
* f13 = wells_peak; expected 586213.0
quietly summarize value if role == "peak"
assert r(N) == 1
scalar f13 = r(mean)
display "wells_peak = " %20.6f f13
* f14 = wells_vs_2010; expected -0.8820266310110014
scalar f14 = (f10/f4-1)*100
display "wells_vs_2010 = " %20.6f f14
* f15 = mmcf_vs_2010; expected 58.62221339609703
scalar f15 = (f11/f5-1)*100
display "mmcf_vs_2010 = " %20.6f f15
* f16 = per_well_vs_2010; expected 60.03375372253637
scalar f16 = (f12/f6-1)*100
display "per_well_vs_2010 = " %20.6f f16
