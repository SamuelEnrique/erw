* Reprint the figures of question q398 of chain 920 from q398.csv (Stata; not run here).
* How much land do America's solar farms cover?
* The csv's first 6 lines are its provenance comment; its header is line 7.
import delimited using "q398.csv", clear varnames(7) rowrange(8) stringcols(1 2 3 4 6 7) asdouble encoding(utf-8)
destring value, replace force
* f1 = m2_all; expected 2852104403.0
quietly summarize value if role == "all"
scalar f1 = r(sum)
display "m2_all = " %20.6f f1
* f2 = n_facilities; expected 6611.0
quietly summarize value if role == "all"
scalar f2 = r(N)
display "n_facilities = " %20.6f f2
* f3 = mw_ac; expected 131573.5
quietly summarize value if role == "mw"
scalar f3 = r(sum)
display "mw_ac = " %20.6f f3
* f4 = km2_all; expected 2852.104403
scalar f4 = f1*1e-06
display "km2_all = " %20.6f f4
* f5 = sq_miles_all; expected 1101.2036663867138
scalar f5 = f1*3.861021585424458e-07
display "sq_miles_all = " %20.6f f5
* f6 = m2_per_mw; expected 21676.890886082685
scalar f6 = f1/f3
display "m2_per_mw = " %20.6f f6
* f7 = m2_TX; expected 578802274.0
quietly summarize value if role == "s_TX"
scalar f7 = r(sum)
display "m2_TX = " %20.6f f7
* f8 = km2_TX; expected 578.802274
scalar f8 = f7*1e-06
display "km2_TX = " %20.6f f8
* f9 = m2_CA; expected 507222307.0
quietly summarize value if role == "s_CA"
scalar f9 = r(sum)
display "m2_CA = " %20.6f f9
* f10 = km2_CA; expected 507.222307
scalar f10 = f9*1e-06
display "km2_CA = " %20.6f f10
* f11 = m2_FL; expected 213004005.0
quietly summarize value if role == "s_FL"
scalar f11 = r(sum)
display "m2_FL = " %20.6f f11
* f12 = km2_FL; expected 213.00400499999998
scalar f12 = f11*1e-06
display "km2_FL = " %20.6f f12
